-- Teacher live window for worksheets (Dec 2026).
-- While a worksheet is open in class, each student's page sends a small progress note: their name, the question they
-- are on, points, which help steps they opened and how they are doing on the lesson objectives. No answers are sent.
-- The teacher's live window (/gcse/live) shows one tile per student and flags anyone idle or stuck.
-- "Ask the teacher" sends a private question about one question to the live window; the teacher replies or marks
-- "coming over".
-- Privacy: names are kept only while the lesson runs, like the class board. Closing the live window deletes every
-- note and question for that class and worksheet, and anything older than 6 hours is deleted automatically.

create table if not exists abity.ws_live (
  group_id uuid not null references abity.groups(id) on delete cascade,
  page text not null,
  token text not null references abity.tokens(token) on delete cascade,
  name text not null,
  state jsonb not null default '{}'::jsonb,
  act_at timestamptz not null default now(),
  seen_at timestamptz not null default now(),
  primary key (group_id, page, token)
);
create table if not exists abity.ws_asks (
  id bigint generated always as identity primary key,
  group_id uuid not null references abity.groups(id) on delete cascade,
  page text not null,
  token text not null references abity.tokens(token) on delete cascade,
  name text not null,
  qnum int not null,
  body text not null check (length(body) between 1 and 400),
  reply text,
  status text not null default 'waiting' check (status in ('waiting', 'replied', 'coming', 'done')),
  at timestamptz not null default now()
);
create index if not exists ws_asks_page on abity.ws_asks (group_id, page);
alter table abity.ws_live enable row level security;
alter table abity.ws_asks enable row level security;
revoke all on abity.ws_live, abity.ws_asks from public, anon, authenticated;

-- Student side: called every 15 to 45 seconds while the worksheet is open, and straight away after an ask.
-- p_active is true when the student has typed or clicked since the last note.
create or replace function public.site_ws_live(p_token text, p_page text, p_name text, p_state jsonb, p_active boolean, p_ask jsonb default null)
returns json language plpgsql security definer set search_path to '' as $$
declare g abity.groups; nm text; q int; t text;
begin
  g := abity.tok_group(p_token);
  if g.id is null then return json_build_object('ok', false, 'reason', 'signin'); end if;
  nm := left(regexp_replace(coalesce(p_name, ''), '[\x00-\x1f<>]', '', 'g'), 60);
  if p_page !~ '^[a-z0-9-]{3,40}$' or length(trim(nm)) < 1 then return json_build_object('ok', false, 'reason', 'bad'); end if;
  if p_state is null or jsonb_typeof(p_state) <> 'object' or length(p_state::text) > 4000 then return json_build_object('ok', false, 'reason', 'big'); end if;
  insert into abity.ws_live (group_id, page, token, name, state, act_at, seen_at)
    values (g.id, p_page, p_token, nm, p_state, now(), now())
    on conflict (group_id, page, token) do update set name = excluded.name, state = excluded.state, seen_at = now(),
      act_at = case when coalesce(p_active, false) then now() else abity.ws_live.act_at end;
  if p_ask is not null then
    q := (p_ask->>'q')::int; t := left(trim(coalesce(p_ask->>'text', '')), 400);
    if q between 1 and 99 and length(t) >= 1
       and (select count(*) from abity.ws_asks where group_id = g.id and page = p_page and token = p_token) < 15 then
      insert into abity.ws_asks (group_id, page, token, name, qnum, body) values (g.id, p_page, p_token, nm, q, t);
    end if;
  end if;
  if random() < 0.02 then
    delete from abity.ws_live where seen_at < now() - interval '6 hours';
    delete from abity.ws_asks where at < now() - interval '6 hours';
  end if;
  return json_build_object('ok', true, 'asks', coalesce((select json_agg(json_build_object('id', id, 'q', qnum, 'text', body, 'reply', reply, 'status', status) order by id)
    from abity.ws_asks where group_id = g.id and page = p_page and token = p_token), '[]'::json));
end $$;

-- Teacher side: admin password or a remembered staff key. Actions: state, reply, coming, done, end.
create or replace function public.site_ws_watch(p_pw text, p_group uuid, p_page text, p_action text, p_args jsonb default '{}'::jsonb)
returns json language plpgsql security definer set search_path to '' as $$
declare a jsonb := coalesce(p_args, '{}'::jsonb); g abity.groups;
begin
  -- 20 wrong passwords in 15 minutes locks this window (not admin) for the rest of the 15 minutes
  if (select count(*) from abity.hw_rate where key = 'wswatch' and at > now() - interval '15 minutes') >= 20 then
    return json_build_object('ok', false, 'reason', 'wait');
  end if;
  if not abity.admin_ok(p_pw) then
    perform public.site_hw_rate('wswatch', 20, 15);
    return json_build_object('ok', false, 'reason', 'pw');
  end if;
  select * into g from abity.groups where id = p_group;
  if g.id is null or p_page !~ '^[a-z0-9-]{3,40}$' then return json_build_object('ok', false, 'reason', 'notfound'); end if;
  if p_action = 'reply' then
    update abity.ws_asks set reply = left(trim(coalesce(a->>'text', '')), 400), status = 'replied'
      where id = (a->>'id')::bigint and group_id = g.id and page = p_page and length(trim(coalesce(a->>'text', ''))) > 0;
  elsif p_action = 'coming' then
    update abity.ws_asks set status = 'coming' where id = (a->>'id')::bigint and group_id = g.id and page = p_page;
  elsif p_action = 'done' then
    update abity.ws_asks set status = 'done' where id = (a->>'id')::bigint and group_id = g.id and page = p_page;
  elsif p_action = 'end' then
    delete from abity.ws_live where group_id = g.id and page = p_page;
    delete from abity.ws_asks where group_id = g.id and page = p_page;
    return json_build_object('ok', true, 'ended', true);
  elsif p_action <> 'state' then
    return json_build_object('ok', false, 'reason', 'action');
  end if;
  return json_build_object('ok', true, 'group', g.year || g.name, 'now', now(),
    'students', coalesce((select json_agg(json_build_object('name', name, 'state', state,
        'idle', extract(epoch from now() - act_at)::int, 'away', extract(epoch from now() - seen_at)::int) order by name)
      from abity.ws_live where group_id = g.id and page = p_page and seen_at > now() - interval '6 hours'), '[]'::json),
    'asks', coalesce((select json_agg(json_build_object('id', id, 'name', name, 'q', qnum, 'text', body, 'reply', reply, 'status', status,
        'ago', extract(epoch from now() - at)::int) order by id)
      from abity.ws_asks where group_id = g.id and page = p_page), '[]'::json));
end $$;

revoke all on function public.site_ws_live(text, text, text, jsonb, boolean, jsonb), public.site_ws_watch(text, uuid, text, text, jsonb) from public;
grant execute on function public.site_ws_live(text, text, text, jsonb, boolean, jsonb), public.site_ws_watch(text, uuid, text, text, jsonb) to anon;
