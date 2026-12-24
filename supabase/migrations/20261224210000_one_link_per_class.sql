-- One link per class for the whole course (24 Dec 2026).
-- A Level classes were two learning groups, one per paper (12A1, 12A2). They become one class (12A) with a teacher
-- for each paper; links already shared for either group open the merged class. GCSE and A Level classes also record the
-- September they started, so their year group works itself out and they finish on their own.
alter table abity.groups add column if not exists teacher_p1 uuid references abity.teachers(id) on delete set null;
alter table abity.groups add column if not exists start_year int;

create table if not exists abity.link_alias (
  link text primary key,
  group_id uuid not null references abity.groups(id) on delete cascade
);
alter table abity.link_alias enable row level security;
revoke all on abity.link_alias from public, anon, authenticated;

-- The school year starts on 1 August (when sign-ins also run out): December 2026 is in 2026
create or replace function abity.academic_year() returns int language sql stable set search_path to '' as $$
  select extract(year from ((now() at time zone 'Europe/London') - interval '7 months'))::int;
$$;
revoke all on function abity.academic_year() from public, anon, authenticated;

-- Merge each pair of paper groups. The Paper 2 group is kept, so its devices and opened work are untouched.
do $$
declare p1 abity.groups; keep abity.groups;
begin
  for keep in select * from abity.groups where course = 'alevel' and not hidden and finished is null and name ~ '^[A-Z]2$' loop
    select * into p1 from abity.groups where year = keep.year and course = 'alevel' and finished is null and name = left(keep.name, 1) || '1';
    if p1.id is not null then
      update abity.groups set teacher_p1 = p1.teacher_id where id = keep.id;
      insert into abity.sent (group_id, kind, ref, at) select keep.id, kind, ref, at from abity.sent where group_id = p1.id on conflict do nothing;
      insert into abity.switches select keep.id, item, lesson from abity.switches where group_id = p1.id on conflict do nothing;
      update abity.tokens set group_id = keep.id, pw_ver = keep.pw_ver where group_id = p1.id and pw_ver = p1.pw_ver;
      insert into abity.link_alias (link, group_id) values (p1.link, keep.id) on conflict do nothing;
      delete from abity.groups where id = p1.id;
    end if;
    update abity.groups set name = left(keep.name, 1) where id = keep.id;
  end loop;
end $$;

update abity.groups set start_year = abity.academic_year() - (year - (abity.course_years(course))[1])
 where course <> 'ks3' and not hidden and finished is null and start_year is null;

-- Puts GCSE and A Level classes in the right year group, and finishes those past the end of their course
create or replace function abity.sync_years() returns void language plpgsql security definer set search_path to '' as $$
declare y int; now_y int := abity.academic_year();
begin
  update abity.groups set finished = now(), year = (abity.course_years(course))[2]
   where course <> 'ks3' and not hidden and finished is null and start_year is not null
     and (abity.course_years(course))[1] + now_y - start_year > (abity.course_years(course))[2];
  for y in reverse 13..9 loop   -- oldest first, so this year's 12A has left before the new 12A moves
    update abity.groups set year = y
     where course <> 'ks3' and not hidden and finished is null and start_year is not null and year <> y
       and (abity.course_years(course))[1] + now_y - start_year = y;
  end loop;
exception when unique_violation then null;   -- two classes with one name: leave them for admin to sort out
end $$;
revoke all on function abity.sync_years() from public, anon, authenticated;

-- Admin: a new class, or changes to one. The year group comes from the September it started.
create or replace function abity.class_save(a jsonb) returns json language plpgsql security definer set search_path to '' as $$
declare g abity.groups; gid uuid := nullif(a->>'group_id', '')::uuid; c text := a->>'course'; nm text := upper(trim(coalesce(a->>'name', '')));
  s int := nullif(a->>'start_year', '')::int; y int; t1 uuid := nullif(a->>'teacher_id', '')::uuid; t2 uuid := nullif(a->>'teacher_p1', '')::uuid;
begin
  if gid is not null then
    select * into g from abity.groups where id = gid and not hidden;
    if g.id is null then return json_build_object('ok', false, 'error', 'Class not found.'); end if;
    -- Only the two GCSE courses can be swapped
    if not (g.course in ('gcse2', 'gcse3') and c in ('gcse2', 'gcse3')) then c := g.course; end if;
  end if;
  if c is null or c not in ('ks3', 'gcse2', 'gcse3', 'alevel') then return json_build_object('ok', false, 'error', 'Choose a course.'); end if;
  if nm !~ '^[A-Z]{1,3}$' then return json_build_object('ok', false, 'error', 'The class letter is one to three letters.'); end if;
  if c <> 'alevel' then t2 := null; end if;
  if g.finished is not null then   -- a finished class keeps its year; only its name and teachers can change
    update abity.groups set name = nm, teacher_id = t1, teacher_p1 = t2 where id = gid;
    return json_build_object('ok', true);
  end if;
  if s is null or s > abity.academic_year() then return json_build_object('ok', false, 'error', 'Choose the September the class started.'); end if;
  y := (abity.course_years(c))[1] + abity.academic_year() - s;
  if y > (abity.course_years(c))[2] then return json_build_object('ok', false, 'error', 'A class that started then has finished the course.'); end if;
  if gid is null then
    insert into abity.groups (year, name, pw, course, teacher_id, teacher_p1, start_year)
      values (y, nm, encode(extensions.gen_random_bytes(12), 'hex'), c, t1, t2, case when c <> 'ks3' then s end);
  else
    update abity.groups set year = y, name = nm, course = c, teacher_id = t1, teacher_p1 = t2,
      start_year = case when c <> 'ks3' then s end where id = gid;
  end if;
  return json_build_object('ok', true);
exception when unique_violation then return json_build_object('ok', false, 'error', 'There is already a class with that letter in that year.');
end $$;
revoke all on function abity.class_save(jsonb) from public, anon, authenticated;

-- A class link, including the old per-paper links
create or replace function public.site_link(p_code text) returns json language plpgsql security definer set search_path to '' as $$
declare g abity.groups; t text; c text := lower(trim(coalesce(p_code, '')));
begin
  perform abity.tidy();
  perform abity.sync_years();
  if abity.limited('link') then return json_build_object('ok', false, 'wait', true); end if;
  select * into g from abity.groups x where not x.hidden
     and (x.link = c or x.id = (select group_id from abity.link_alias where link = c));
  if g.id is null then perform abity.fail('link'); return json_build_object('ok', false); end if;
  t := encode(extensions.gen_random_bytes(24), 'hex');
  insert into abity.tokens (token, group_id, pw_ver) values (t, g.id, g.pw_ver);
  return json_build_object('ok', true, 'token', t, 'year', g.year, 'group', g.name, 'course', g.course);
end $$;

-- Homework results go to the Paper 1 teacher for Paper 1 homework (if there is one), otherwise the class teacher
create or replace function abity.hw_groups(p_hw uuid) returns json language sql stable security definer set search_path to '' as $$
  select coalesce(json_agg(json_build_object('year', g.year, 'name', g.name,
           'email', coalesce(t.email, (select v from abity.config where k = 'teacher_email'))) order by g.year, g.name), '[]'::json)
  from abity.homeworks h join abity.groups g on (h.course is not null and g.course = h.course) or (h.course is null and g.year = h.year)
  left join abity.teachers t on t.id = case when h.paper = 1 then coalesce(g.teacher_p1, g.teacher_id) else g.teacher_id end
  where h.id = p_hw and (not g.hidden or g.name = 'DEMO') and g.finished is null;
$$;
revoke all on function abity.hw_groups(uuid) from public, anon, authenticated;

create or replace function abity.year_admin(p_action text, a jsonb) returns json
language plpgsql security definer set search_path to '' as $$
declare g abity.groups; snap jsonb; made jsonb; y int; gid uuid := nullif(a->>'group_id', '')::uuid;
begin
  if p_action = 'year_plan' then
    select v::jsonb into snap from abity.config where k = 'year_move';
    return json_build_object('ok', true, 'moved_at', snap->>'at',
      'finished', coalesce((select json_agg(json_build_object('id', id, 'year', year, 'name', name, 'course', course, 'link', link, 'at', finished,
          'teacher_id', teacher_id, 'teacher_p1', teacher_p1, 'start_year', start_year) order by finished desc, year, name)
        from abity.groups where finished is not null and not hidden), '[]'::json));

  elsif p_action = 'group_year' then
    select * into g from abity.groups where id = gid and not hidden and finished is null and course = 'ks3';
    y := (a->>'year')::int;
    if g.id is null or y is null then return json_build_object('ok', false, 'error', 'Class not found.'); end if;
    if y < (abity.course_years(g.course))[1] or y > (abity.course_years(g.course))[2] then
      return json_build_object('ok', false, 'error', 'That course doesn''t run in Year ' || y || '.');
    end if;
    update abity.groups set year = y where id = g.id;
    return json_build_object('ok', true);

  elsif p_action = 'group_finish' then
    update abity.groups set finished = case when (a->>'on')::boolean then now() end where id = gid and not hidden;
    return json_build_object('ok', true);

  elsif p_action = 'year_move' then
    perform pg_advisory_xact_lock(hashtext('abity.year_move'));
    select v::jsonb into snap from abity.config where k = 'year_move';
    if (snap->>'at')::timestamptz > now() - interval '6 months' then
      return json_build_object('ok', false, 'error', 'Classes have already been moved up this year.');
    end if;
    select jsonb_agg(jsonb_build_object('id', id, 'year', year, 'name', name, 'course', course, 'teacher_id', teacher_id)) into snap
      from abity.groups where not hidden and finished is null and course = 'ks3';
    update abity.groups set finished = now()
      where course = 'ks3' and not hidden and finished is null and year >= (abity.course_years(course))[2];
    for y in reverse 12..7 loop   -- oldest first, so 8Q has left Year 8 before 7Q arrives
      update abity.groups set year = y + 1 where course = 'ks3' and year = y and not hidden and finished is null;
    end loop;
    -- Fresh, empty classes for the first year of each course
    with n as (
      insert into abity.groups (year, name, pw, teacher_id, course)
      select (x->>'year')::int, x->>'name', encode(extensions.gen_random_bytes(12), 'hex'), nullif(x->>'teacher_id', '')::uuid, x->>'course'
        from jsonb_array_elements(snap) x where (x->>'year')::int = (abity.course_years(x->>'course'))[1]
      on conflict do nothing returning id)
    select coalesce(jsonb_agg(id), '[]'::jsonb) into made from n;
    insert into abity.config (k, v) values ('year_move', jsonb_build_object('at', now(), 'groups', snap, 'made', made)::text)
      on conflict (k) do update set v = excluded.v;
    return json_build_object('ok', true);

  elsif p_action = 'year_undo' then
    perform pg_advisory_xact_lock(hashtext('abity.year_move'));
    select v::jsonb into snap from abity.config where k = 'year_move';
    if snap is null then return json_build_object('ok', false, 'error', 'There is nothing to undo.'); end if;
    if exists (select 1 from abity.tokens t where t.group_id in (select x::uuid from jsonb_array_elements_text(snap->'made') x))
       or exists (select 1 from abity.sent t where t.group_id in (select x::uuid from jsonb_array_elements_text(snap->'made') x))
       or exists (select 1 from abity.switches t where t.group_id in (select x::uuid from jsonb_array_elements_text(snap->'made') x)) then
      return json_build_object('ok', false, 'error', 'The new classes are already in use, so this can''t be undone in one go. Change classes one at a time below.');
    end if;
    delete from abity.groups where id in (select x::uuid from jsonb_array_elements_text(snap->'made') x);
    for y in 7..13 loop           -- youngest first
      update abity.groups gr set year = y, finished = null
        from jsonb_array_elements(snap->'groups') x where gr.id = (x->>'id')::uuid and (x->>'year')::int = y;
    end loop;
    delete from abity.config where k = 'year_move';
    return json_build_object('ok', true);
  end if;
  return json_build_object('ok', false, 'error', 'unknown action');
exception when unique_violation then
  return json_build_object('ok', false, 'error', 'There is already a class with that name in that year. Move or finish that one first.');
end $$;
revoke all on function abity.year_admin(text, jsonb) from public, anon, authenticated;

create or replace function public.site_state(p_token text) returns json language plpgsql security definer set search_path to '' as $$
declare g abity.groups;
begin
  perform abity.sync_years();
  g := abity.tok_group(p_token);
  if g.id is null then return json_build_object('ok', false); end if;
  return json_build_object('ok', true, 'year', g.year, 'group', g.name, 'course', g.course, 'finished', g.finished is not null,
    'items', coalesce((select json_agg(json_build_object('item', i.item, 'year', i.year, 'term', i.term, 'title', i.title, 'sub', i.sub, 'href', i.href,
        'lessons', (select json_agg(json_build_object('lesson', l.lesson, 'title', l.title,
                     'open', s.group_id is not null, 'key', case when s.group_id is not null then l.key end) order by l.sort)
                    from abity.lessons l left join abity.switches s on s.group_id = g.id and s.item = l.item and s.lesson = l.lesson
                    where l.item = i.item)) order by i.year, i.term, i.sort)
      from abity.items i where (i.year = g.year and g.course = 'ks3')
         or (i.year < g.year and exists (select 1 from abity.switches w where w.group_id = g.id and w.item = i.item))), '[]'::json));
end $$;

create or replace function public.site_admin(p_pw text, p_action text, p_args jsonb default '{}'::jsonb) returns json language plpgsql security definer set search_path to '' as $$
declare a jsonb := coalesce(p_args, '{}'::jsonb); gid uuid; k text;
begin
  if abity.limited() then return json_build_object('ok', false, 'wait', true); end if;
  if not abity.admin_ok(p_pw) then perform abity.fail(); return json_build_object('ok', false, 'auth', false); end if;

  perform abity.sync_years();

  if p_action = 'list' then
    return json_build_object('ok', true, 'academic_year', abity.academic_year(),
      'groups', coalesce((select json_agg(json_build_object('id', id, 'year', year, 'name', name, 'teacher_id', teacher_id, 'course', course, 'link', link,
          'teacher_p1', teacher_p1, 'start_year', start_year)
          order by year, course, name) from abity.groups where not hidden and finished is null), '[]'::json),
      'teachers', coalesce((select json_agg(json_build_object('id', id, 'name', name, 'email', email) order by created_at) from abity.teachers), '[]'::json),
      'sent', coalesce((select json_agg(json_build_object('group_id', group_id, 'kind', kind, 'ref', ref, 'at', at)) from abity.sent), '[]'::json),
      'items', coalesce((select json_agg(json_build_object('item', i.item, 'year', i.year, 'term', i.term, 'title', i.title, 'href', i.href,
          'lessons', (select json_agg(json_build_object('lesson', l.lesson, 'title', l.title) order by l.sort) from abity.lessons l where l.item = i.item))
          order by i.year, i.term, i.sort) from abity.items i), '[]'::json),
      'switches', coalesce((select json_agg(json_build_object('group_id', group_id, 'item', item, 'lesson', lesson)) from abity.switches), '[]'::json));
  elsif p_action = 'class_save' then
    return abity.class_save(a);
  elsif p_action like 'board\_%' then
    return abity.board_admin(p_action, a);
  elsif p_action in ('year_plan', 'year_move', 'year_undo', 'group_year', 'group_finish') then
    return abity.year_admin(p_action, a);
  elsif p_action = 'remember' then
    -- A key for this device: admin and the class board then work without the password (kept as a hash only)
    k := 'sk_' || encode(extensions.gen_random_bytes(32), 'hex');
    insert into abity.staff_keys (hash) values (encode(extensions.digest(k, 'sha256'), 'hex'));
    return json_build_object('ok', true, 'key', k);
  elsif p_action = 'forget' then
    delete from abity.staff_keys where hash = encode(extensions.digest(p_pw, 'sha256'), 'hex');
    return json_build_object('ok', true);
  elsif p_action = 'forget_all' then
    delete from abity.staff_keys;
    return json_build_object('ok', true);
  elsif p_action like 'hw\_%' then
    return abity.hw_admin(p_action, a);
  elsif p_action = 'demo' then
    return abity.demo_token(coalesce((a->>'year')::int, 7));
  elsif p_action = 'results' then
    return json_build_object('ok', true, 'questions', abity.results((a->>'year')::int, nullif(a->>'group_id','')::uuid, a->>'item'),
      'confidence', abity.conf_results((a->>'year')::int, nullif(a->>'group_id','')::uuid, a->>'item'));
  elsif p_action = 'results_clear' then
    delete from abity.answers an using abity.tokens t, abity.groups g
     where an.token = t.token and t.group_id = g.id and g.id = (a->>'group_id')::uuid
       and an.item = a->>'item' and an.qid like (a->>'lesson') || ':%';
    delete from abity.confidence cf using abity.tokens t, abity.groups g
     where cf.token = t.token and t.group_id = g.id and g.id = (a->>'group_id')::uuid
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
  elsif p_action = 'switch_copy' then
    -- Make every KS3 group in the year match this group's switches for one workbook
    gid := (a->>'group_id')::uuid;
    delete from abity.switches s using abity.groups g, abity.groups me
     where me.id = gid and s.group_id = g.id and g.year = me.year and g.course = 'ks3' and g.finished is null and g.id <> gid and s.item = a->>'item';
    insert into abity.switches
      select g.id, s.item, s.lesson from abity.switches s, abity.groups g, abity.groups me
       where me.id = gid and s.group_id = gid and s.item = a->>'item' and g.year = me.year and g.course = 'ks3' and not g.hidden and g.finished is null and g.id <> gid
      on conflict do nothing;
    return json_build_object('ok', true);
  elsif p_action = 'mark' then
    if a->>'kind' not in ('prep', 'ws', 'hw') then return json_build_object('ok', false, 'error', 'unknown kind'); end if;
    if (a->>'on')::boolean then
      insert into abity.sent (group_id, kind, ref) values ((a->>'group_id')::uuid, a->>'kind', a->>'ref') on conflict do nothing;
    else
      delete from abity.sent where group_id = (a->>'group_id')::uuid and kind = a->>'kind' and ref = a->>'ref';
    end if;
    return json_build_object('ok', true);
  elsif p_action in ('teacher_save', 'teacher_delete') then
    return abity.team_admin(p_action, a);
  elsif p_action = 'group_set' then
    if a ? 'teacher_id' then update abity.groups set teacher_id = nullif(a->>'teacher_id','')::uuid where id = (a->>'group_id')::uuid; end if;
    if a ? 'course' then update abity.groups set course = a->>'course' where id = (a->>'group_id')::uuid and course <> 'ks3' and a->>'course' in ('gcse2', 'gcse3'); end if;
    return json_build_object('ok', true);
  elsif p_action = 'group_link' then
    -- A new link: the old one stops working. Devices already signed in stay signed in.
    update abity.groups set link = abity.new_link() where id = (a->>'group_id')::uuid;
    delete from abity.link_alias where group_id = (a->>'group_id')::uuid;
    return json_build_object('ok', true);
  elsif p_action = 'group_signout' then
    -- Signs out every device in the group (they open the class link again to come back)
    update abity.groups set pw_ver = pw_ver + 1 where id = (a->>'group_id')::uuid;
    delete from abity.tokens t using abity.groups g where t.group_id = g.id and g.id = (a->>'group_id')::uuid and t.pw_ver <> g.pw_ver;
    return json_build_object('ok', true);
  elsif p_action = 'admin_pw' then
    if length(coalesce(a->>'new','')) < 10 then return json_build_object('ok', false, 'error', 'Use 10 or more characters.'); end if;
    update abity.config set v = extensions.crypt(a->>'new', extensions.gen_salt('bf', 10)) where k = 'admin_pw';
    return json_build_object('ok', true);
  end if;
  return json_build_object('ok', false, 'error', 'unknown action');
exception when check_violation then return json_build_object('ok', false, 'error', 'Check the details and try again.');
end $$;
revoke all on function public.site_link(text), public.site_state(text), public.site_admin(text, text, jsonb) from public;
grant execute on function public.site_link(text), public.site_state(text), public.site_admin(text, text, jsonb) to anon;
