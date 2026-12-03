-- Teacher board: a live three-screen lesson board (teacher laptop, class screen, student devices).
-- Decks hold scenes (a diagram, code or question, a private teacher script, an interaction mode and the right answer).
-- A session runs one deck for one group. Students answer with shapes, true/false or by drawing on the diagram.
-- Privacy: answers are linked to the device's random sign-in code and shown to the teacher only as "Student 1, 2, 3"
-- (numbered in the order they first answer). No names. A session's answers are deleted when the teacher ends it,
-- and any session more than a day old is deleted with its answers.
-- The teacher laptop and the class screen use their own random keys, made when the session starts, so live polling
-- never sends the admin password. The class screen key can only read; it never sees the script or the right answer
-- until the teacher reveals it.

create table if not exists abity.board_decks (
  id uuid primary key default gen_random_uuid(),
  title text not null check (length(title) between 1 and 120),
  course text check (course in ('ks3', 'gcse3', 'gcse2', 'alevel')),
  scenes jsonb not null check (jsonb_typeof(scenes) = 'array' and jsonb_array_length(scenes) between 1 and 60),
  created_at timestamptz not null default now()
);
create table if not exists abity.board_sessions (
  id uuid primary key default gen_random_uuid(),
  group_id uuid not null references abity.groups(id) on delete cascade,
  deck_id uuid not null references abity.board_decks(id) on delete cascade,
  teach_key text not null unique,
  screen_key text not null unique,
  idx int not null default 0,
  overlay text not null default 'none' check (overlay in ('none', 'chart', 'heatmap', 'spotlight')),
  spot int,
  reveal boolean not null default false,
  locked boolean not null default false,
  opened_at timestamptz not null default now(),
  ended boolean not null default false
);
create table if not exists abity.board_people (
  session_id uuid not null references abity.board_sessions(id) on delete cascade,
  token text not null references abity.tokens(token) on delete cascade,
  alias int not null,
  primary key (session_id, token),
  unique (session_id, alias)
);
create table if not exists abity.board_answers (
  session_id uuid not null references abity.board_sessions(id) on delete cascade,
  scene int not null,
  token text not null references abity.tokens(token) on delete cascade,
  choice int,
  strokes jsonb,
  at timestamptz not null default now(),
  primary key (session_id, scene, token)
);
alter table abity.board_decks enable row level security;
alter table abity.board_sessions enable row level security;
alter table abity.board_people enable row level security;
alter table abity.board_answers enable row level security;
revoke all on abity.board_decks, abity.board_sessions, abity.board_people, abity.board_answers from anon, authenticated;

-- The parts of a scene that students and the class screen may see (no script, no right answer)
create or replace function abity.board_public(sc jsonb) returns jsonb language sql immutable set search_path to '' as $$
  select jsonb_build_object('title', sc->'title', 'mode', coalesce(sc->>'mode', 'display'), 'media', sc->'media',
    'prompt', sc->'prompt', 'options', sc->'options');
$$;
create or replace function abity.board_scene(s abity.board_sessions) returns jsonb language sql stable security definer set search_path to '' as $$
  select scenes->s.idx from abity.board_decks where id = s.deck_id;
$$;
create or replace function abity.board_max(mode text) returns int language sql immutable set search_path to '' as $$
  select case mode when 'shapes' then 3 when 'tf' then 1 else -1 end;
$$;
-- Vote counts and drawings for the current scene
create or replace function abity.board_counts(s abity.board_sessions) returns json language sql stable security definer set search_path to '' as $$
  select json_agg(coalesce((select count(*) from abity.board_answers a where a.session_id = s.id and a.scene = s.idx and a.choice = c), 0) order by c)
  from generate_series(0, greatest(abity.board_max(abity.board_scene(s)->>'mode'), 0)) c;
$$;
create or replace function abity.board_drawings(s abity.board_sessions, only_alias int) returns json language sql stable security definer set search_path to '' as $$
  select coalesce(json_agg(json_build_object('n', p.alias, 'strokes', a.strokes) order by p.alias), '[]'::json)
  from abity.board_answers a join abity.board_people p on p.session_id = a.session_id and p.token = a.token
  where a.session_id = s.id and a.scene = s.idx and a.strokes is not null and (only_alias is null or p.alias = only_alias);
$$;
-- The live session for a group (started in the last 3 hours and not ended)
create or replace function abity.board_live(gid uuid) returns abity.board_sessions language sql stable security definer set search_path to '' as $$
  select * from abity.board_sessions where group_id = gid and not ended and opened_at > now() - interval '3 hours' order by opened_at desc limit 1;
$$;

-- Student device: the scene on the board now, and this device's own answer
create or replace function public.site_board(p_token text) returns json language plpgsql security definer set search_path to '' as $$
declare g abity.groups; s abity.board_sessions; sc jsonb; a abity.board_answers; n int;
begin
  g := abity.tok_group(p_token);
  if g.id is null then return json_build_object('ok', false); end if;
  s := abity.board_live(g.id);
  if s.id is null then return json_build_object('ok', true, 'live', false); end if;
  sc := abity.board_scene(s);
  select * into a from abity.board_answers where session_id = s.id and scene = s.idx and token = p_token;
  select count(*) into n from jsonb_array_elements((select scenes from abity.board_decks where id = s.deck_id));
  return json_build_object('ok', true, 'live', true, 'sid', s.id, 'idx', s.idx, 'of', n, 'scene', abity.board_public(sc),
    'locked', s.locked, 'correct', case when s.reveal then sc->'correct' end, 'choice', a.choice, 'strokes', a.strokes);
end $$;

-- Student device: answer the current scene (a shape or true/false, or drawing strokes). Answers can change until locked.
create or replace function public.site_board_answer(p_token text, p_sid uuid, p_idx int, p_choice int, p_strokes jsonb) returns json
language plpgsql security definer set search_path to '' as $$
declare g abity.groups; s abity.board_sessions; mode text; nxt int;
begin
  g := abity.tok_group(p_token);
  if g.id is null then return json_build_object('ok', false); end if;
  select * into s from abity.board_sessions where id = p_sid and group_id = g.id and not ended and opened_at > now() - interval '3 hours';
  if s.id is null or s.idx <> p_idx then return json_build_object('ok', false, 'moved', true); end if;
  if s.locked then return json_build_object('ok', false, 'locked', true); end if;
  mode := abity.board_scene(s)->>'mode';
  if mode in ('shapes', 'tf') then
    if p_choice is null or p_choice < 0 or p_choice > abity.board_max(mode) then return json_build_object('ok', false); end if;
    p_strokes := null;
  elsif mode = 'draw' then
    if p_strokes is null or jsonb_typeof(p_strokes) <> 'array' then return json_build_object('ok', false); end if;
    if jsonb_array_length(p_strokes) > 40 or length(p_strokes::text) > 60000 then
      return json_build_object('ok', false, 'error', 'too much drawing');
    end if;
    p_choice := null;
  else
    return json_build_object('ok', false);
  end if;
  if not exists (select 1 from abity.board_people where session_id = s.id and token = p_token) then
    select coalesce(max(alias), 0) + 1 into nxt from abity.board_people where session_id = s.id;
    insert into abity.board_people (session_id, token, alias) values (s.id, p_token, nxt) on conflict do nothing;
  end if;
  insert into abity.board_answers (session_id, scene, token, choice, strokes) values (s.id, s.idx, p_token, p_choice, p_strokes)
    on conflict (session_id, scene, token) do update set choice = excluded.choice, strokes = excluded.strokes, at = now();
  return json_build_object('ok', true);
end $$;

-- Class screen: the scene, and whatever the teacher has chosen to show (chart, heatmap or one anonymous drawing)
create or replace function public.site_board_screen(p_key text) returns json language plpgsql security definer set search_path to '' as $$
declare s abity.board_sessions; sc jsonb; g abity.groups; n int;
begin
  select * into s from abity.board_sessions where screen_key = p_key and length(p_key) >= 20;
  if s.id is null or s.ended or s.opened_at < now() - interval '3 hours' then return json_build_object('ok', false); end if;
  select * into g from abity.groups where id = s.group_id;
  sc := abity.board_scene(s);
  select count(*) into n from jsonb_array_elements((select scenes from abity.board_decks where id = s.deck_id));
  return json_build_object('ok', true, 'group', g.year || g.name, 'idx', s.idx, 'of', n, 'scene', abity.board_public(sc), 'overlay', s.overlay,
    'correct', case when s.reveal then sc->'correct' end,
    'counts', case when s.overlay = 'chart' then abity.board_counts(s) end,
    'answered', (select count(*) from abity.board_answers a where a.session_id = s.id and a.scene = s.idx),
    'drawings', case when s.overlay = 'heatmap' then abity.board_drawings(s, null) when s.overlay = 'spotlight' and s.spot is not null then abity.board_drawings(s, s.spot) end);
end $$;

-- Teacher laptop: everything (script, right answer, live counts and every drawing) plus the controls
create or replace function public.site_board_teach(p_key text, p_action text, p_args jsonb default '{}'::jsonb) returns json
language plpgsql security definer set search_path to '' as $$
declare s abity.board_sessions; a jsonb := coalesce(p_args, '{}'::jsonb); d abity.board_decks; g abity.groups;
begin
  select * into s from abity.board_sessions where teach_key = p_key and length(p_key) >= 20;
  if s.id is null or s.ended then return json_build_object('ok', false); end if;
  if p_action = 'goto' then
    update abity.board_sessions set idx = greatest(0, least((a->>'idx')::int, jsonb_array_length((select scenes from abity.board_decks where id = s.deck_id)) - 1)),
      overlay = 'none', spot = null, reveal = false, locked = false where id = s.id;
  elsif p_action = 'overlay' then
    update abity.board_sessions set overlay = case when a->>'mode' in ('none', 'chart', 'heatmap', 'spotlight') then a->>'mode' else 'none' end,
      spot = case when a->>'mode' = 'spotlight' then (a->>'n')::int end where id = s.id;
  elsif p_action = 'reveal' then
    update abity.board_sessions set reveal = coalesce((a->>'on')::boolean, true), locked = true where id = s.id;
  elsif p_action = 'lock' then
    update abity.board_sessions set locked = coalesce((a->>'on')::boolean, true) where id = s.id;
  elsif p_action = 'clear' then
    delete from abity.board_answers where session_id = s.id and scene = s.idx;
    update abity.board_sessions set overlay = 'none', spot = null, reveal = false, locked = false where id = s.id;
  elsif p_action = 'end' then
    delete from abity.board_answers where session_id = s.id;
    delete from abity.board_people where session_id = s.id;
    update abity.board_sessions set ended = true where id = s.id;
    return json_build_object('ok', true, 'ended', true);
  elsif p_action <> 'state' then
    return json_build_object('ok', false, 'error', 'unknown action');
  end if;
  select * into s from abity.board_sessions where id = s.id;
  select * into d from abity.board_decks where id = s.deck_id;
  select * into g from abity.groups where id = s.group_id;
  return json_build_object('ok', true, 'group', g.year || g.name, 'deck', d.title, 'scenes', d.scenes, 'idx', s.idx, 'overlay', s.overlay, 'spot', s.spot,
    'reveal', s.reveal, 'locked', s.locked, 'screen_key', s.screen_key,
    'devices', (select count(*) from abity.tokens t where t.group_id = g.id and t.pw_ver = g.pw_ver and t.created_at >= abity.year_start()),
    'answered', (select count(*) from abity.board_answers x where x.session_id = s.id and x.scene = s.idx),
    'counts', abity.board_counts(s), 'drawings', abity.board_drawings(s, null));
end $$;

-- Admin (through site_admin): decks and starting a session
create or replace function abity.board_admin(p_action text, a jsonb) returns json language plpgsql security definer set search_path to '' as $$
declare s abity.board_sessions; d abity.board_decks; k1 text; k2 text;
begin
  delete from abity.board_sessions where opened_at < now() - interval '1 day';
  if p_action = 'board_list' then
    return json_build_object('ok', true,
      'decks', coalesce((select json_agg(json_build_object('id', id, 'title', title, 'course', course, 'scenes', jsonb_array_length(scenes), 'created_at', created_at) order by created_at desc) from abity.board_decks), '[]'::json),
      'groups', coalesce((select json_agg(json_build_object('id', id, 'year', year, 'name', name, 'demo', hidden) order by hidden, year, name) from abity.groups where year >= 7), '[]'::json),
      'live', coalesce((select json_agg(json_build_object('group_id', group_id, 'deck_id', deck_id, 'teach_key', teach_key, 'opened_at', opened_at))
                        from abity.board_sessions where not ended and opened_at > now() - interval '3 hours'), '[]'::json));
  elsif p_action = 'board_deck_save' then
    insert into abity.board_decks (title, course, scenes) values (a->>'title', nullif(a->>'course', ''), a->'scenes') returning * into d;
    return json_build_object('ok', true, 'id', d.id);
  elsif p_action = 'board_deck_delete' then
    delete from abity.board_decks where id = (a->>'id')::uuid;
    return json_build_object('ok', true);
  elsif p_action = 'board_start' then
    update abity.board_sessions set ended = true where group_id = (a->>'group_id')::uuid and not ended;
    delete from abity.board_answers x using abity.board_sessions y where x.session_id = y.id and y.ended;
    delete from abity.board_people x using abity.board_sessions y where x.session_id = y.id and y.ended;
    k1 := encode(extensions.gen_random_bytes(24), 'hex'); k2 := encode(extensions.gen_random_bytes(16), 'hex');
    insert into abity.board_sessions (group_id, deck_id, teach_key, screen_key) values ((a->>'group_id')::uuid, (a->>'deck_id')::uuid, k1, k2) returning * into s;
    return json_build_object('ok', true, 'teach_key', s.teach_key);
  end if;
  return json_build_object('ok', false, 'error', 'unknown action');
end $$;

revoke all on function abity.board_public(jsonb), abity.board_scene(abity.board_sessions), abity.board_max(text), abity.board_counts(abity.board_sessions),
  abity.board_drawings(abity.board_sessions, int), abity.board_live(uuid), abity.board_admin(text, jsonb) from public, anon, authenticated;
revoke all on function public.site_board(text), public.site_board_answer(text, uuid, int, int, jsonb), public.site_board_screen(text), public.site_board_teach(text, text, jsonb) from public;
grant execute on function public.site_board(text), public.site_board_answer(text, uuid, int, int, jsonb), public.site_board_screen(text), public.site_board_teach(text, text, jsonb) to anon;

-- site_admin: as in 20261128100000, plus the board_ actions
create or replace function public.site_admin(p_pw text, p_action text, p_args jsonb DEFAULT '{}'::jsonb) returns json language plpgsql security definer set search_path to '' as $function$
declare a jsonb := coalesce(p_args, '{}'::jsonb); gid uuid;
begin
  if abity.limited() then return json_build_object('ok', false, 'wait', true); end if;
  if not abity.admin_ok(p_pw) then perform abity.fail(); return json_build_object('ok', false, 'auth', false); end if;

  if p_action = 'list' then
    return json_build_object('ok', true,
      'groups', coalesce((select json_agg(json_build_object('id', id, 'year', year, 'name', name, 'pw', pw, 'teacher_id', teacher_id, 'course', course,
          'pos_year', pos_year, 'pos_term', pos_term, 'pos_week', pos_week) order by year, name) from abity.groups where not hidden), '[]'::json),
      'teachers', coalesce((select json_agg(json_build_object('id', id, 'name', name, 'email', email) order by created_at) from abity.teachers), '[]'::json),
      'sent', coalesce((select json_agg(json_build_object('group_id', group_id, 'kind', kind, 'ref', ref, 'at', at)) from abity.sent), '[]'::json),
      'items', coalesce((select json_agg(json_build_object('item', i.item, 'year', i.year, 'term', i.term, 'title', i.title,
          'lessons', (select json_agg(json_build_object('lesson', l.lesson, 'title', l.title) order by l.sort) from abity.lessons l where l.item = i.item))
          order by i.year, i.term, i.sort) from abity.items i), '[]'::json),
      'switches', coalesce((select json_agg(json_build_object('group_id', group_id, 'item', item, 'lesson', lesson)) from abity.switches), '[]'::json));
  elsif p_action like 'hw\_%' or p_action = 'teacher_email' then
    return abity.hw_admin(p_action, a);
  elsif p_action like 'poll\_%' then
    return abity.poll_admin(p_action, a);
  elsif p_action like 'board\_%' then
    return abity.board_admin(p_action, a);
  elsif p_action in ('teacher_save', 'teacher_delete', 'group_save', 'group_pos', 'mark') then
    return abity.team_admin(p_action, a);
  elsif p_action = 'demo' then
    return abity.demo_token(coalesce((a->>'year')::int, 7));
  elsif p_action = 'results' then
    return json_build_object('ok', true, 'questions', abity.results((a->>'year')::int, nullif(a->>'group_id','')::uuid, a->>'item'),
      'confidence', abity.conf_results((a->>'year')::int, nullif(a->>'group_id','')::uuid, a->>'item'));
  elsif p_action = 'results_clear' then
    delete from abity.answers an using abity.tokens t, abity.groups g
     where an.token = t.token and t.group_id = g.id and g.year = (a->>'year')::int
       and (nullif(a->>'group_id','') is null or g.id = (a->>'group_id')::uuid)
       and an.item = a->>'item' and an.qid like (a->>'lesson') || ':%';
    delete from abity.confidence cf using abity.tokens t, abity.groups g
     where cf.token = t.token and t.group_id = g.id and g.year = (a->>'year')::int
       and (nullif(a->>'group_id','') is null or g.id = (a->>'group_id')::uuid)
       and cf.item = a->>'item' and cf.lesson = a->>'lesson';
    return json_build_object('ok', true);
  elsif p_action = 'switch' then
    gid := (a->>'group_id')::uuid;
    if (a->>'on')::boolean then
      insert into abity.switches values (gid, a->>'item', a->>'lesson') on conflict do nothing;
    else
      delete from abity.switches where group_id = gid and item = a->>'item' and lesson = a->>'lesson';
    end if;
    return json_build_object('ok', true);
  elsif p_action = 'switch_year' then
    if (a->>'on')::boolean then
      insert into abity.switches select id, a->>'item', a->>'lesson' from abity.groups where year = (a->>'year')::int on conflict do nothing;
    else
      delete from abity.switches s using abity.groups g where s.group_id = g.id and g.year = (a->>'year')::int and s.item = a->>'item' and s.lesson = a->>'lesson';
    end if;
    return json_build_object('ok', true);
  elsif p_action = 'group_pw' then
    update abity.groups set pw = lower(trim(a->>'pw')), pw_ver = pw_ver + 1 where id = (a->>'group_id')::uuid;
    delete from abity.tokens t using abity.groups g where t.group_id = g.id and t.pw_ver <> g.pw_ver;
    return json_build_object('ok', true);
  elsif p_action = 'group_delete' then
    delete from abity.groups where id = (a->>'group_id')::uuid;
    return json_build_object('ok', true);
  elsif p_action in ('admin_pw', 'site_pw') then
    if length(coalesce(a->>'new','')) < (case when p_action = 'admin_pw' then 10 else 4 end) then
      return json_build_object('ok', false, 'error', 'too short');
    end if;
    update abity.config set v = extensions.crypt(case when p_action = 'site_pw' then lower(trim(a->>'new')) else a->>'new' end, extensions.gen_salt('bf', 10)) where k = p_action;
    return json_build_object('ok', true);
  end if;
  return json_build_object('ok', false, 'error', 'unknown action');
exception when unique_violation then return json_build_object('ok', false, 'error', 'That group already exists.');
         when check_violation then return json_build_object('ok', false, 'error', 'Check the name (1-12 characters) and password (4-40 characters).');
end $function$;
