-- Mark schemes and answer keys live on the server, not in the public pages.
--   abity.mark_bank: one row per prep page or worksheet (kind 'prep' or 'ws'), written by the page builders.
--   abity.ws_checks: the AI check result per device and question (one check per worksheet question, three per prep
--                    question), keyed by a one-way hash of the sign-in code, page and question. No names, no answers.
-- Worksheets hand in through hw-submit, so each worksheet also has a small row in abity.homeworks (source 'ws'),
-- kept out of the admin homework library and the public homework page.
create table if not exists abity.mark_bank (
  page text primary key,
  kind text not null check (kind in ('prep', 'ws')),
  data jsonb not null,
  updated_at timestamptz not null default now()
);
create table if not exists abity.ws_checks (
  key text primary key,
  page text not null,
  qid text not null,
  tries int not null default 1,
  result jsonb not null,
  at timestamptz not null default now()
);
alter table abity.mark_bank enable row level security;
alter table abity.ws_checks enable row level security;
revoke all on abity.mark_bank, abity.ws_checks from anon, authenticated;

-- Is this device signed in, and has its group's teacher opened this worksheet? Prep pages need only a sign-in.
create or replace function public.site_mark_gate(p_token text, p_page text, p_kind text)
returns json language plpgsql stable security definer set search_path to '' as $$
declare g abity.groups;
begin
  g := abity.tok_group(p_token);
  if g.id is null then return json_build_object('ok', false, 'reason', 'signin'); end if;
  if p_kind = 'ws' and not g.hidden and not exists (select 1 from abity.sent s where s.group_id = g.id and s.kind = 'ws' and s.ref = p_page) then
    return json_build_object('ok', false, 'reason', 'closed');
  end if;
  return json_build_object('ok', true, 'year', g.year, 'group', g.name, 'course', g.course);
end $$;
revoke all on function public.site_mark_gate(text, text, text) from anon, authenticated;
grant execute on function public.site_mark_gate(text, text, text) to service_role;

-- Old checks are deleted after 30 days
create or replace function abity.ws_checks_tidy() returns void language sql security definer set search_path to '' as $$
  delete from abity.ws_checks where at < now() - interval '30 days';
$$;

-- Keep worksheet rows out of the homework library and the public homework page
create or replace function public.site_hw(p_code text)
returns json language plpgsql security definer set search_path to '' as $function$
declare h abity.homeworks;
begin
  select * into h from abity.homeworks where code = p_code and coalesce(source, '') <> 'ws';
  if h.id is null then return json_build_object('ok', false); end if;
  if not h.open then return json_build_object('ok', false, 'closed', true, 'title', h.title); end if;
  return json_build_object('ok', true, 'code', h.code, 'year', h.year, 'hw', h.student,
    'groups', (select coalesce(json_agg(json_build_object('year', (x->>'year')::int, 'name', x->>'name')), '[]'::json)
               from json_array_elements(abity.hw_groups(h.id)) x where x->>'name' <> 'DEMO'));
end $function$;

-- Admin homework library: leave worksheet rows out (edits the existing function in place)
do $do$
declare d text; a text := 'order by h.created_at desc) from abity.homeworks h)';
begin
  d := pg_get_functiondef('abity.hw_admin'::regproc);
  if position('coalesce(h.source' in d) = 0 then
    if position(a in d) = 0 then raise exception 'hw_admin has changed: update this migration'; end if;
    d := replace(d, a, 'order by h.created_at desc) from abity.homeworks h where coalesce(h.source, '''') <> ''ws'')');
    execute d;
  end if;
end $do$;
