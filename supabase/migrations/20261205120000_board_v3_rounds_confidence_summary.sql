-- Teacher board v3. Everything here runs on every board, whatever the deck:
--   * Vote again (peer instruction): after answers close, the teacher can start round 2 of the same question. Round 1's
--     answers are kept under their own number so the laptop can show the change.
--   * Confidence: after answering, a student can tap Sure / Not sure / Guessing. The laptop shows who was confidently wrong.
--   * Prep count: a deck can name its prep page ("prep" in the deck's meta). The laptop shows how many of the group's
--     devices reached 75% and 100% of that prep (from abity.prep_notes, no names), and devices that haven't reached 75%
--     see the deck's catch-up task on their board page.
--   * Long typed answers (up to 600 characters) for explain questions and "your turn" exam answers.
--   * End-of-lesson summary: before a board ends, the board-summary function emails the teacher every question's results,
--     with the names behind each misconception (site_board_summary, service role only). Then the board ends and every
--     answer and name is deleted, as before.
-- Answer numbers: slide question = slide number; round 2 = 1000 + slide; a route's check question = 10000 + slide * 100 + route.

alter table abity.board_sessions add column if not exists round int not null default 1 check (round in (1, 2));
alter table abity.board_answers add column if not exists conf smallint check (conf between 0 and 2);   -- 0 sure, 1 not sure, 2 guessing
alter table abity.board_answers drop constraint if exists board_answers_txt_len;
alter table abity.board_answers add constraint board_answers_txt_len check (txt is null or length(txt) <= 600);
alter table abity.board_decks add column if not exists meta jsonb not null default '{}'::jsonb;        -- {"prep": "<page id>", "catchup": "..."}

-- The parts of a scene students and the class screen may see (v1 plus "long" for explain answers)
create or replace function abity.board_public(sc jsonb) returns jsonb language sql immutable set search_path to '' as $$
  select jsonb_build_object('title', sc->'title', 'mode', coalesce(sc->>'mode', 'display'), 'media', sc->'media',
    'prompt', sc->'prompt', 'options', sc->'options', 'long', coalesce(sc->'long', 'false'::jsonb));
$$;

create or replace function abity.board_key(s abity.board_sessions) returns int language sql immutable set search_path to '' as $$
  select case when s.sub and s.route is not null then 10000 + s.idx * 100 + s.route when s.round = 2 then 1000 + s.idx else s.idx end;
$$;

create or replace function abity.board_counts_k(s abity.board_sessions, k int) returns json language sql stable security definer set search_path to '' as $$
  select json_agg(coalesce((select count(*) from abity.board_answers a where a.session_id = s.id and a.scene = k and a.choice = c), 0) order by c)
  from generate_series(0, greatest(abity.board_max(abity.board_scene(s)->>'mode'), 0)) c;
$$;
create or replace function abity.board_counts(s abity.board_sessions) returns json language sql stable security definer set search_path to '' as $$
  select abity.board_counts_k(s, abity.board_key(s));
$$;
create or replace function abity.board_who_k(s abity.board_sessions, k int) returns json language sql stable security definer set search_path to '' as $$
  select coalesce(json_agg(json_build_object('n', p.alias, 'name', p.name, 'choice', a.choice, 'text', a.txt, 'conf', a.conf) order by p.alias), '[]'::json)
  from abity.board_answers a join abity.board_people p on p.session_id = a.session_id and p.token = a.token
  where a.session_id = s.id and a.scene = k and (a.choice is not null or a.txt is not null);
$$;
create or replace function abity.board_who(s abity.board_sessions) returns json language sql stable security definer set search_path to '' as $$
  select abity.board_who_k(s, abity.board_key(s));
$$;
-- The deck's prep: how many of the group's devices reached 75% and 100% (no names)
create or replace function abity.board_prep(s abity.board_sessions) returns json language sql stable security definer set search_path to '' as $$
  select case when d.meta ? 'prep' then json_build_object('page', d.meta->>'prep',
      'p75', (select count(distinct n.token) from abity.prep_notes n join abity.tokens t on t.token = n.token
              where t.group_id = s.group_id and n.page = d.meta->>'prep' and n.level = 75),
      'p100', (select count(distinct n.token) from abity.prep_notes n join abity.tokens t on t.token = n.token
              where t.group_id = s.group_id and n.page = d.meta->>'prep' and n.level = 100)) end
  from abity.board_decks d where d.id = s.deck_id;
$$;

-- Student device
create or replace function public.site_board(p_token text) returns json language plpgsql security definer set search_path to '' as $$
declare g abity.groups; s abity.board_sessions; sc jsonb; a abity.board_answers; n int; d abity.board_decks; cu text;
begin
  g := abity.tok_group(p_token);
  if g.id is null then return json_build_object('ok', false); end if;
  s := abity.board_live(g.id);
  if s.id is null then return json_build_object('ok', true, 'live', false); end if;
  sc := abity.board_scene(s);
  select * into d from abity.board_decks where id = s.deck_id;
  select * into a from abity.board_answers where session_id = s.id and scene = abity.board_key(s) and token = p_token;
  n := jsonb_array_length(d.scenes);
  if d.meta ? 'prep' and d.meta ? 'catchup' and not exists (select 1 from abity.prep_notes where token = p_token and page = d.meta->>'prep' and level = 75) then
    cu := d.meta->>'catchup';
  end if;
  return json_build_object('ok', true, 'live', true, 'sid', s.id, 'idx', s.idx, 'key', abity.board_key(s), 'check', s.sub and s.route is not null,
    'round', s.round, 'of', n, 'scene', abity.board_public(sc),
    'steps', abity.board_steps(sc, s.step), 'catchup', cu,
    'locked', s.locked, 'correct', case when s.reveal then abity.board_correct(sc) end, 'choice', a.choice, 'strokes', a.strokes, 'text', a.txt, 'conf', a.conf,
    'result', case when s.reveal and a.txt is not null then (select m.kind from abity.board_match(sc, s.marks->(abity.board_key(s)::text), a.txt) m) end);
end $$;

-- Student device: answer (as v2, with long typed answers up to 600 characters)
create or replace function public.site_board_send(p_token text, p_sid uuid, p_key int, p_choice int, p_strokes jsonb, p_text text, p_name text) returns json
language plpgsql security definer set search_path to '' as $$
declare g abity.groups; s abity.board_sessions; sc jsonb; mode text; nxt int;
begin
  g := abity.tok_group(p_token);
  if g.id is null then return json_build_object('ok', false); end if;
  select * into s from abity.board_sessions where id = p_sid and group_id = g.id and not ended and opened_at > now() - interval '3 hours';
  if s.id is null or abity.board_key(s) <> p_key then return json_build_object('ok', false, 'moved', true); end if;
  if s.locked then return json_build_object('ok', false, 'locked', true); end if;
  sc := abity.board_scene(s); mode := sc->>'mode';
  if mode in ('shapes', 'tf') then
    if p_choice is null or p_choice < 0 or p_choice > abity.board_max(mode) then return json_build_object('ok', false); end if;
    p_strokes := null; p_text := null;
  elsif mode = 'type' then
    p_text := btrim(regexp_replace(coalesce(p_text, ''), '\s+', ' ', 'g'));
    if p_text = '' then return json_build_object('ok', false, 'error', 'empty'); end if;
    if length(p_text) > (case when sc->>'long' = 'true' then 600 else 200 end) then return json_build_object('ok', false, 'error', 'too long'); end if;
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

-- Student device: how sure they are of the answer they sent (0 sure, 1 not sure, 2 guessing)
create or replace function public.site_board_conf(p_token text, p_sid uuid, p_key int, p_conf int) returns json
language plpgsql security definer set search_path to '' as $$
declare g abity.groups; s abity.board_sessions;
begin
  g := abity.tok_group(p_token);
  if g.id is null or p_conf is null or p_conf not between 0 and 2 then return json_build_object('ok', false); end if;
  select * into s from abity.board_sessions where id = p_sid and group_id = g.id and not ended and opened_at > now() - interval '3 hours';
  if s.id is null or abity.board_key(s) <> p_key then return json_build_object('ok', false, 'moved', true); end if;
  if s.locked then return json_build_object('ok', false, 'locked', true); end if;
  update abity.board_answers set conf = p_conf where session_id = s.id and scene = p_key and token = p_token;
  return json_build_object('ok', found);
end $$;

-- Class screen (as v2, plus the round)
create or replace function public.site_board_screen(p_key text) returns json language plpgsql security definer set search_path to '' as $$
declare s abity.board_sessions; sc jsonb; g abity.groups; n int; mode text;
begin
  select * into s from abity.board_sessions where screen_key = p_key and length(p_key) >= 20;
  if s.id is null or s.ended or s.opened_at < now() - interval '3 hours' then return json_build_object('ok', false); end if;
  select * into g from abity.groups where id = s.group_id;
  sc := abity.board_scene(s); mode := coalesce(sc->>'mode', 'display');
  select jsonb_array_length(scenes) into n from abity.board_decks where id = s.deck_id;
  return json_build_object('ok', true, 'group', g.year || g.name, 'idx', s.idx, 'key', abity.board_key(s), 'check', s.sub and s.route is not null, 'round', s.round,
    'of', n, 'scene', abity.board_public(sc), 'overlay', s.overlay, 'steps', abity.board_steps(sc, s.step),
    'correct', case when s.reveal then abity.board_correct(sc) end,
    'counts', case when s.overlay = 'chart' and mode in ('shapes', 'tf') then abity.board_counts(s) end,
    'groups', case when s.overlay = 'chart' and mode = 'type' then abity.board_groups(s) end,
    'response', case when s.overlay = 'response' then s.spot_text end,
    'answered', (select count(*) from abity.board_answers a where a.session_id = s.id and a.scene = abity.board_key(s)),
    'drawings', case when s.overlay = 'heatmap' then abity.board_drawings(s, null) when s.overlay = 'spotlight' and s.spot is not null then abity.board_drawings(s, s.spot) end);
end $$;

-- Teacher laptop (as v2, plus vote again, round 1 results, confidence, prep count and the start time)
create or replace function public.site_board_teach(p_key text, p_action text, p_args jsonb default '{}'::jsonb) returns json
language plpgsql security definer set search_path to '' as $$
declare s abity.board_sessions; a jsonb := coalesce(p_args, '{}'::jsonb); d abity.board_decks; g abity.groups; r int; k text; t text; arr jsonb; sc jsonb;
begin
  select * into s from abity.board_sessions where teach_key = p_key and length(p_key) >= 20;
  if s.id is null or s.ended then return json_build_object('ok', false); end if;
  select * into d from abity.board_decks where id = s.deck_id;
  if p_action = 'goto' then
    update abity.board_sessions set idx = greatest(0, least((a->>'idx')::int, jsonb_array_length(d.scenes) - 1)),
      overlay = 'none', spot = null, spot_text = null, reveal = false, locked = false, sub = false, route = null, step = 0, round = 1 where id = s.id;
  elsif p_action = 'overlay' then
    update abity.board_sessions set overlay = case when a->>'mode' in ('none', 'chart', 'heatmap', 'spotlight', 'response') then a->>'mode' else 'none' end,
      spot = case when a->>'mode' = 'spotlight' then (a->>'n')::int end,
      spot_text = case when a->>'mode' = 'response' then left(btrim(coalesce(a->>'text', '')), 600) end where id = s.id;
  elsif p_action = 'reveal' then
    update abity.board_sessions set reveal = coalesce((a->>'on')::boolean, true), locked = true where id = s.id;
  elsif p_action = 'lock' then
    update abity.board_sessions set locked = coalesce((a->>'on')::boolean, true) where id = s.id;
  elsif p_action = 'clear' then
    delete from abity.board_answers where session_id = s.id and scene = abity.board_key(s);
    update abity.board_sessions set overlay = 'none', spot = null, spot_text = null, reveal = false, locked = false,
      marks = marks - abity.board_key(s)::text where id = s.id;
  elsif p_action = 'revote' then
    -- Peer instruction: discuss in pairs, then answer the same question again. Round 1's answers are kept.
    if s.sub or coalesce(d.scenes->s.idx->>'mode', 'display') not in ('shapes', 'tf', 'type') then return json_build_object('ok', false); end if;
    update abity.board_sessions set round = case when coalesce((a->>'on')::boolean, true) then 2 else 1 end,
      overlay = 'none', spot = null, spot_text = null, reveal = false, locked = not coalesce((a->>'on')::boolean, true), route = null where id = s.id;
  elsif p_action = 'route' then
    r := (a->>'r')::int;
    if r is null or jsonb_typeof(d.scenes->s.idx->'routes'->r) <> 'object' then return json_build_object('ok', false, 'error', 'no such route'); end if;
    update abity.board_sessions set route = r, sub = jsonb_typeof(d.scenes->s.idx->'routes'->r->'check') = 'object',
      overlay = 'none', spot = null, spot_text = null, reveal = false, locked = false where id = s.id;
  elsif p_action = 'back' then
    update abity.board_sessions set sub = false, overlay = 'none', spot = null, spot_text = null, reveal = false, locked = true where id = s.id;
  elsif p_action = 'unroute' then
    update abity.board_sessions set route = null, sub = false, overlay = 'none', spot = null, spot_text = null, reveal = false,
      locked = coalesce(d.scenes->s.idx->>'mode', 'display') <> 'display' where id = s.id;
  elsif p_action = 'step' then
    sc := abity.board_scene(s);
    update abity.board_sessions set step = greatest(0, least(coalesce((a->>'n')::int, 0),
      case when jsonb_typeof(sc->'steps') = 'array' then jsonb_array_length(sc->'steps') else 0 end)) where id = s.id;
  elsif p_action = 'markok' then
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
  return json_build_object('ok', true, 'group', g.year || g.name, 'deck', d.title, 'meta', d.meta, 'scenes', d.scenes, 'idx', s.idx, 'overlay', s.overlay, 'spot', s.spot,
    'reveal', s.reveal, 'locked', s.locked, 'screen_key', s.screen_key, 'opened_at', s.opened_at,
    'key', abity.board_key(s), 'sub', s.sub, 'route', s.route, 'step', s.step, 'spot_text', s.spot_text, 'round', s.round,
    'marks', coalesce(s.marks->(abity.board_key(s)::text), '[]'::jsonb),
    'devices', (select count(*) from abity.tokens t where t.group_id = g.id and t.pw_ver = g.pw_ver and t.created_at >= abity.year_start()),
    'answered', (select count(*) from abity.board_answers x where x.session_id = s.id and x.scene = abity.board_key(s)),
    'counts', abity.board_counts(s), 'drawings', abity.board_drawings(s, null), 'who', abity.board_who(s),
    'prev', case when s.round = 2 and not s.sub then json_build_object('counts', abity.board_counts_k(s, s.idx), 'who', abity.board_who_k(s, s.idx),
      'marks', coalesce(s.marks->(s.idx::text), '[]'::jsonb)) end,
    'prep', abity.board_prep(s));
end $$;

-- For the board-summary function only (service role): everything needed for the end-of-lesson email
create or replace function public.site_board_summary(p_key text) returns json language plpgsql security definer set search_path to '' as $$
declare s abity.board_sessions; d abity.board_decks; g abity.groups; em text;
begin
  select * into s from abity.board_sessions where teach_key = p_key and length(p_key) >= 20 and not ended;
  if s.id is null then return json_build_object('ok', false); end if;
  select * into d from abity.board_decks where id = s.deck_id;
  select * into g from abity.groups where id = s.group_id;
  select coalesce(t.email, (select v from abity.config where k = 'teacher_email')) into em from abity.teachers t where t.id = g.teacher_id;
  if em is null then select v into em from abity.config where k = 'teacher_email'; end if;
  return json_build_object('ok', true, 'email', em, 'year', g.year, 'group', g.name, 'demo', g.hidden, 'deck', d.title, 'scenes', d.scenes,
    'opened_at', s.opened_at, 'marks', s.marks, 'prep', abity.board_prep(s),
    'devices', (select count(*) from abity.tokens t where t.group_id = g.id and t.pw_ver = g.pw_ver and t.created_at >= abity.year_start()),
    'answers', coalesce((select json_agg(json_build_object('k', a.scene, 'n', p.alias, 'name', p.name, 'choice', a.choice, 'text', a.txt, 'conf', a.conf) order by a.scene, p.alias)
      from abity.board_answers a join abity.board_people p on p.session_id = a.session_id and p.token = a.token where a.session_id = s.id and a.strokes is null), '[]'::json));
end $$;

-- Decks keep their deck-level settings (prep page and catch-up task) in meta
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
    insert into abity.board_decks (title, course, scenes, meta) values (a->>'title', nullif(a->>'course', ''), a->'scenes',
      jsonb_strip_nulls(jsonb_build_object('prep', nullif(left(a->>'prep', 40), ''), 'catchup', nullif(left(a->>'catchup', 600), '')))) returning * into d;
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

revoke all on function abity.board_counts_k(abity.board_sessions, int), abity.board_who_k(abity.board_sessions, int), abity.board_prep(abity.board_sessions),
  abity.board_admin(text, jsonb) from public, anon, authenticated;
revoke all on function public.site_board_conf(text, uuid, int, int), public.site_board_summary(text) from public, anon, authenticated;
grant execute on function public.site_board_conf(text, uuid, int, int) to anon;
grant execute on function public.site_board_summary(text) to service_role;
revoke all on function public.site_board(text), public.site_board_screen(text), public.site_board_teach(text, text, jsonb),
  public.site_board_send(text, uuid, int, int, jsonb, text, text) from public;
grant execute on function public.site_board(text), public.site_board_screen(text), public.site_board_teach(text, text, jsonb),
  public.site_board_send(text, uuid, int, int, jsonb, text, text) to anon;
