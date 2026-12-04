-- Teacher board v2: typed answers, routes after a question closes, lesson sections, step-by-step reveals,
-- side-by-side comparisons, and student names on the teacher laptop only.
-- Everything in v1 still works: decks without the new fields behave exactly as before.
--
-- Privacy change (agreed Dec 2026): a student's device now sends the name they typed with each answer. It is held
-- in board_people for that board only, shown on the teacher laptop only (never on the class screen or another
-- student's device), and deleted with every answer when the teacher ends the board, and always within a day.
--
-- Routes: a scene can carry "routes" (see _tools/board_decks/README.md). The teacher laptop works out which route
-- the results suggest. Choosing one shows its script on the laptop and, if it has a follow-up "check" question,
-- puts that question on the class screen and student devices. A check question's answers are kept under their
-- own number (10000 + slide * 100 + route), so the slide's own answers are untouched.

alter table abity.board_sessions
  add column if not exists sub boolean not null default false,       -- a route's check question is on the board
  add column if not exists route int,                                 -- the route chosen for this slide
  add column if not exists step int not null default 0,               -- steps revealed so far (worked solutions)
  add column if not exists spot_text text,                            -- one typed answer shown on the class screen
  add column if not exists marks jsonb not null default '{}'::jsonb;  -- answers marked correct by hand, per question
alter table abity.board_sessions drop constraint if exists board_sessions_overlay_check;
alter table abity.board_sessions add constraint board_sessions_overlay_check
  check (overlay in ('none', 'chart', 'heatmap', 'spotlight', 'response'));
alter table abity.board_answers add column if not exists txt text;
alter table abity.board_answers drop constraint if exists board_answers_txt_len;
alter table abity.board_answers add constraint board_answers_txt_len check (txt is null or length(txt) <= 200);
alter table abity.board_people add column if not exists name text;
alter table abity.board_people drop constraint if exists board_people_name_len;
alter table abity.board_people add constraint board_people_name_len check (name is null or length(name) <= 40);

-- Typed answers are compared ignoring case, extra spaces and a full stop (or ! or ?) at the end
create or replace function abity.board_norm(t text) returns text language sql immutable set search_path to '' as $$
  select regexp_replace(lower(regexp_replace(btrim(coalesce(t, '')), '\s+', ' ', 'g')), '\s*[.!?]+$', '');
$$;

-- Which answers the board is collecting now: the slide, or a route's check question
create or replace function abity.board_key(s abity.board_sessions) returns int language sql immutable set search_path to '' as $$
  select case when s.sub and s.route is not null then 10000 + s.idx * 100 + s.route else s.idx end;
$$;

create or replace function abity.board_scene(s abity.board_sessions) returns jsonb language sql stable security definer set search_path to '' as $$
  select case when s.sub and s.route is not null and jsonb_typeof(scenes->s.idx->'routes'->s.route->'check') = 'object' then
      jsonb_build_object('title', 'Check question') || (scenes->s.idx->'routes'->s.route->'check')
    else scenes->s.idx end
  from abity.board_decks where id = s.deck_id;
$$;

-- The right answer as students see it once revealed: an option number, or the first accepted typed answer
create or replace function abity.board_correct(sc jsonb) returns jsonb language sql immutable set search_path to '' as $$
  select case when sc->>'mode' = 'type' then sc->'accept'->0 else sc->'correct' end;
$$;

-- Steps of a worked solution revealed so far
create or replace function abity.board_steps(sc jsonb, n int) returns jsonb language sql immutable set search_path to '' as $$
  select case when jsonb_typeof(sc->'steps') = 'array' then
    coalesce((select jsonb_agg(v order by o) from jsonb_array_elements(sc->'steps') with ordinality t(v, o) where o <= n), '[]'::jsonb) end;
$$;

-- What a typed answer matches: ok (accepted, or marked correct by hand), a listed wrong answer, or other
create or replace function abity.board_match(sc jsonb, extra jsonb, t text) returns table (kind text, ord int, label text)
language plpgsql immutable set search_path to '' as $$
declare n text := abity.board_norm(t); i int := 0; w jsonb;
begin
  if exists (select 1 from jsonb_array_elements_text(coalesce(sc->'accept', '[]'::jsonb)) x where abity.board_norm(x) = n)
     or exists (select 1 from jsonb_array_elements_text(case when jsonb_typeof(extra) = 'array' then extra else '[]'::jsonb end) x where x = n) then
    return query select 'ok'::text, 0, 'Correct'::text; return;
  end if;
  for w in select v from jsonb_array_elements(coalesce(sc->'wrong', '[]'::jsonb)) v loop
    i := i + 1;
    if exists (select 1 from jsonb_array_elements_text(case when jsonb_typeof(w->'answers') = 'array' then w->'answers' else jsonb_build_array(coalesce(w->>'answer', '')) end) x
               where x <> '' and abity.board_norm(x) = n) then
      return query select 'wrong'::text, i, coalesce(w->'answers'->>0, w->>'answer'); return;
    end if;
  end loop;
  return query select 'other'::text, 999, 'Other answers'::text;
end $$;

create or replace function abity.board_counts(s abity.board_sessions) returns json language sql stable security definer set search_path to '' as $$
  select json_agg(coalesce((select count(*) from abity.board_answers a where a.session_id = s.id and a.scene = abity.board_key(s) and a.choice = c), 0) order by c)
  from generate_series(0, greatest(abity.board_max(abity.board_scene(s)->>'mode'), 0)) c;
$$;
create or replace function abity.board_drawings(s abity.board_sessions, only_alias int) returns json language sql stable security definer set search_path to '' as $$
  select coalesce(json_agg(json_build_object('n', p.alias, 'strokes', a.strokes) order by p.alias), '[]'::json)
  from abity.board_answers a join abity.board_people p on p.session_id = a.session_id and p.token = a.token
  where a.session_id = s.id and a.scene = abity.board_key(s) and a.strokes is not null and (only_alias is null or p.alias = only_alias);
$$;
-- Typed answers grouped for the class screen: correct, each listed wrong answer, other. No names.
create or replace function abity.board_groups(s abity.board_sessions) returns json language sql stable security definer set search_path to '' as $$
  select coalesce(json_agg(json_build_object('kind', g.kind, 'label', g.label, 'n', g.n) order by g.ord), '[]'::json)
  from (select m.kind, m.ord, m.label, count(*) n
        from abity.board_answers a, lateral abity.board_match(abity.board_scene(s), s.marks->(abity.board_key(s)::text), a.txt) m
        where a.session_id = s.id and a.scene = abity.board_key(s) and a.txt is not null
        group by m.kind, m.ord, m.label) g;
$$;
-- Teacher laptop only: who answered what (names as the students typed them on their own device)
create or replace function abity.board_who(s abity.board_sessions) returns json language sql stable security definer set search_path to '' as $$
  select coalesce(json_agg(json_build_object('n', p.alias, 'name', p.name, 'choice', a.choice, 'text', a.txt) order by p.alias), '[]'::json)
  from abity.board_answers a join abity.board_people p on p.session_id = a.session_id and p.token = a.token
  where a.session_id = s.id and a.scene = abity.board_key(s) and (a.choice is not null or a.txt is not null);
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
  select * into a from abity.board_answers where session_id = s.id and scene = abity.board_key(s) and token = p_token;
  select count(*) into n from jsonb_array_elements((select scenes from abity.board_decks where id = s.deck_id));
  return json_build_object('ok', true, 'live', true, 'sid', s.id, 'idx', s.idx, 'key', abity.board_key(s), 'check', s.sub and s.route is not null,
    'of', n, 'scene', abity.board_public(sc), 'steps', abity.board_steps(sc, s.step),
    'locked', s.locked, 'correct', case when s.reveal then abity.board_correct(sc) end, 'choice', a.choice, 'strokes', a.strokes, 'text', a.txt,
    'result', case when s.reveal and a.txt is not null then (select m.kind from abity.board_match(sc, s.marks->(abity.board_key(s)::text), a.txt) m) end);
end $$;

-- Student device: answer the current question (a shape or true/false, a typed answer, or drawing strokes).
-- p_key is the "key" from site_board, so an answer can't land on a different question. Answers can change until closed.
create or replace function public.site_board_send(p_token text, p_sid uuid, p_key int, p_choice int, p_strokes jsonb, p_text text, p_name text) returns json
language plpgsql security definer set search_path to '' as $$
declare g abity.groups; s abity.board_sessions; mode text; nxt int;
begin
  g := abity.tok_group(p_token);
  if g.id is null then return json_build_object('ok', false); end if;
  select * into s from abity.board_sessions where id = p_sid and group_id = g.id and not ended and opened_at > now() - interval '3 hours';
  if s.id is null or abity.board_key(s) <> p_key then return json_build_object('ok', false, 'moved', true); end if;
  if s.locked then return json_build_object('ok', false, 'locked', true); end if;
  mode := abity.board_scene(s)->>'mode';
  if mode in ('shapes', 'tf') then
    if p_choice is null or p_choice < 0 or p_choice > abity.board_max(mode) then return json_build_object('ok', false); end if;
    p_strokes := null; p_text := null;
  elsif mode = 'type' then
    p_text := btrim(regexp_replace(coalesce(p_text, ''), '\s+', ' ', 'g'));
    if p_text = '' then return json_build_object('ok', false, 'error', 'empty'); end if;
    if length(p_text) > 200 then return json_build_object('ok', false, 'error', 'too long'); end if;
    p_choice := null; p_strokes := null;
  elsif mode = 'draw' then
    if p_strokes is null or jsonb_typeof(p_strokes) <> 'array' then return json_build_object('ok', false); end if;
    if jsonb_array_length(p_strokes) > 40 or length(p_strokes::text) > 60000 then
      return json_build_object('ok', false, 'error', 'too much drawing');
    end if;
    p_choice := null; p_text := null;
  else
    return json_build_object('ok', false);
  end if;
  p_name := nullif(left(btrim(regexp_replace(coalesce(p_name, ''), '\s+', ' ', 'g')), 40), '');
  if not exists (select 1 from abity.board_people where session_id = s.id and token = p_token) then
    select coalesce(max(alias), 0) + 1 into nxt from abity.board_people where session_id = s.id;
    insert into abity.board_people (session_id, token, alias, name) values (s.id, p_token, nxt, p_name) on conflict do nothing;
  elsif p_name is not null then
    update abity.board_people set name = p_name where session_id = s.id and token = p_token;
  end if;
  insert into abity.board_answers (session_id, scene, token, choice, strokes, txt) values (s.id, abity.board_key(s), p_token, p_choice, p_strokes, p_text)
    on conflict (session_id, scene, token) do update set choice = excluded.choice, strokes = excluded.strokes, txt = excluded.txt, at = now();
  return json_build_object('ok', true);
end $$;

-- v1 student pages still open in a browser keep working (no name, the slide number as the key)
create or replace function public.site_board_answer(p_token text, p_sid uuid, p_idx int, p_choice int, p_strokes jsonb) returns json
language sql security definer set search_path to '' as $$
  select public.site_board_send(p_token, p_sid, p_idx, p_choice, p_strokes, null, null);
$$;

-- Class screen: the scene, and only what the teacher chooses to show. Never names, never the script.
create or replace function public.site_board_screen(p_key text) returns json language plpgsql security definer set search_path to '' as $$
declare s abity.board_sessions; sc jsonb; g abity.groups; n int; mode text;
begin
  select * into s from abity.board_sessions where screen_key = p_key and length(p_key) >= 20;
  if s.id is null or s.ended or s.opened_at < now() - interval '3 hours' then return json_build_object('ok', false); end if;
  select * into g from abity.groups where id = s.group_id;
  sc := abity.board_scene(s); mode := coalesce(sc->>'mode', 'display');
  select count(*) into n from jsonb_array_elements((select scenes from abity.board_decks where id = s.deck_id));
  return json_build_object('ok', true, 'group', g.year || g.name, 'idx', s.idx, 'key', abity.board_key(s), 'check', s.sub and s.route is not null,
    'of', n, 'scene', abity.board_public(sc), 'overlay', s.overlay, 'steps', abity.board_steps(sc, s.step),
    'correct', case when s.reveal then abity.board_correct(sc) end,
    'counts', case when s.overlay = 'chart' and mode in ('shapes', 'tf') then abity.board_counts(s) end,
    'groups', case when s.overlay = 'chart' and mode = 'type' then abity.board_groups(s) end,
    'response', case when s.overlay = 'response' then s.spot_text end,
    'answered', (select count(*) from abity.board_answers a where a.session_id = s.id and a.scene = abity.board_key(s)),
    'drawings', case when s.overlay = 'heatmap' then abity.board_drawings(s, null) when s.overlay = 'spotlight' and s.spot is not null then abity.board_drawings(s, s.spot) end);
end $$;

-- Teacher laptop: everything (scripts, right answers, names, live results) plus the controls
create or replace function public.site_board_teach(p_key text, p_action text, p_args jsonb default '{}'::jsonb) returns json
language plpgsql security definer set search_path to '' as $$
declare s abity.board_sessions; a jsonb := coalesce(p_args, '{}'::jsonb); d abity.board_decks; g abity.groups; r int; k text; t text; arr jsonb; sc jsonb;
begin
  select * into s from abity.board_sessions where teach_key = p_key and length(p_key) >= 20;
  if s.id is null or s.ended then return json_build_object('ok', false); end if;
  select * into d from abity.board_decks where id = s.deck_id;
  if p_action = 'goto' then
    update abity.board_sessions set idx = greatest(0, least((a->>'idx')::int, jsonb_array_length(d.scenes) - 1)),
      overlay = 'none', spot = null, spot_text = null, reveal = false, locked = false, sub = false, route = null, step = 0 where id = s.id;
  elsif p_action = 'overlay' then
    update abity.board_sessions set overlay = case when a->>'mode' in ('none', 'chart', 'heatmap', 'spotlight', 'response') then a->>'mode' else 'none' end,
      spot = case when a->>'mode' = 'spotlight' then (a->>'n')::int end,
      spot_text = case when a->>'mode' = 'response' then left(btrim(coalesce(a->>'text', '')), 200) end where id = s.id;
  elsif p_action = 'reveal' then
    update abity.board_sessions set reveal = coalesce((a->>'on')::boolean, true), locked = true where id = s.id;
  elsif p_action = 'lock' then
    update abity.board_sessions set locked = coalesce((a->>'on')::boolean, true) where id = s.id;
  elsif p_action = 'clear' then
    delete from abity.board_answers where session_id = s.id and scene = abity.board_key(s);
    update abity.board_sessions set overlay = 'none', spot = null, spot_text = null, reveal = false, locked = false,
      marks = marks - abity.board_key(s)::text where id = s.id;
  elsif p_action = 'route' then
    -- Choose a route: its script shows on the laptop; its check question (if it has one) goes on the board
    r := (a->>'r')::int;
    if r is null or jsonb_typeof(d.scenes->s.idx->'routes'->r) <> 'object' then return json_build_object('ok', false, 'error', 'no such route'); end if;
    update abity.board_sessions set route = r, sub = jsonb_typeof(d.scenes->s.idx->'routes'->r->'check') = 'object',
      overlay = 'none', spot = null, spot_text = null, reveal = false, locked = false where id = s.id;
  elsif p_action = 'back' then
    -- Back to the slide's own question (its answers are still there, closed)
    update abity.board_sessions set sub = false, overlay = 'none', spot = null, spot_text = null, reveal = false, locked = true where id = s.id;
  elsif p_action = 'unroute' then
    update abity.board_sessions set route = null, sub = false, overlay = 'none', spot = null, spot_text = null, reveal = false,
      locked = coalesce(d.scenes->s.idx->>'mode', 'display') <> 'display' where id = s.id;
  elsif p_action = 'step' then
    sc := abity.board_scene(s);
    update abity.board_sessions set step = greatest(0, least(coalesce((a->>'n')::int, 0),
      case when jsonb_typeof(sc->'steps') = 'array' then jsonb_array_length(sc->'steps') else 0 end)) where id = s.id;
  elsif p_action = 'markok' then
    -- Mark a typed answer correct (or not) by hand: applies to every identical answer on this question
    k := abity.board_key(s)::text; t := abity.board_norm(a->>'text');
    if t = '' then return json_build_object('ok', false); end if;
    arr := coalesce(s.marks->k, '[]'::jsonb);
    arr := coalesce((select jsonb_agg(x) from jsonb_array_elements_text(arr) x where x <> t), '[]'::jsonb);
    if coalesce((a->>'on')::boolean, true) then arr := arr || to_jsonb(t); end if;
    update abity.board_sessions set marks = jsonb_set(marks, array[k], arr) where id = s.id;
  elsif p_action = 'end' then
    delete from abity.board_answers where session_id = s.id;
    delete from abity.board_people where session_id = s.id;
    update abity.board_sessions set ended = true where id = s.id;
    return json_build_object('ok', true, 'ended', true);
  elsif p_action <> 'state' then
    return json_build_object('ok', false, 'error', 'unknown action');
  end if;
  select * into s from abity.board_sessions where id = s.id;
  select * into g from abity.groups where id = s.group_id;
  return json_build_object('ok', true, 'group', g.year || g.name, 'deck', d.title, 'scenes', d.scenes, 'idx', s.idx, 'overlay', s.overlay, 'spot', s.spot,
    'reveal', s.reveal, 'locked', s.locked, 'screen_key', s.screen_key,
    'key', abity.board_key(s), 'sub', s.sub, 'route', s.route, 'step', s.step, 'spot_text', s.spot_text,
    'marks', coalesce(s.marks->(abity.board_key(s)::text), '[]'::jsonb),
    'devices', (select count(*) from abity.tokens t where t.group_id = g.id and t.pw_ver = g.pw_ver and t.created_at >= abity.year_start()),
    'answered', (select count(*) from abity.board_answers x where x.session_id = s.id and x.scene = abity.board_key(s)),
    'counts', abity.board_counts(s), 'drawings', abity.board_drawings(s, null), 'who', abity.board_who(s));
end $$;

revoke all on function abity.board_norm(text), abity.board_key(abity.board_sessions), abity.board_correct(jsonb), abity.board_steps(jsonb, int),
  abity.board_match(jsonb, jsonb, text), abity.board_groups(abity.board_sessions), abity.board_who(abity.board_sessions) from public, anon, authenticated;
revoke all on function public.site_board_send(text, uuid, int, int, jsonb, text, text) from public;
grant execute on function public.site_board_send(text, uuid, int, int, jsonb, text, text) to anon;
revoke all on function public.site_board(text), public.site_board_answer(text, uuid, int, int, jsonb), public.site_board_screen(text), public.site_board_teach(text, text, jsonb) from public;
grant execute on function public.site_board(text), public.site_board_answer(text, uuid, int, int, jsonb), public.site_board_screen(text), public.site_board_teach(text, text, jsonb) to anon;
