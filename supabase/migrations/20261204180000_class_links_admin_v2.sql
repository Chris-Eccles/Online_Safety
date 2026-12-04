-- Class links and the cleaned-up admin (4 Dec 2026).
-- Students no longer type a site password or a group password: each learning group has its own link
-- (abity.co.uk/c/<code>). Opening it signs the device in to that group, as the old passwords did.
-- Groups now: Years 7-9 KS3 Q R S U V W X; GCSE M and N in Year 9 (three-year course), Year 10 and Year 11.

-- 1. A link code for every group
create or replace function abity.new_link() returns text language plpgsql volatile set search_path to '' as $$
declare c text; alphabet text := 'abcdefghjkmnpqrstuvwxyz23456789'; i int;
begin
  loop
    c := ''; for i in 1..8 loop c := c || substr(alphabet, 1 + floor(random() * length(alphabet))::int, 1); end loop;
    exit when not exists (select 1 from abity.groups where link = c);
  end loop;
  return c;
end $$;
revoke all on function abity.new_link() from public, anon, authenticated;

alter table abity.groups add column if not exists link text;
update abity.groups set link = abity.new_link() where link is null;
alter table abity.groups alter column link set not null;
alter table abity.groups alter column link set default abity.new_link();
do $$ begin
  if not exists (select 1 from pg_constraint where conname = 'groups_link_key') then
    alter table abity.groups add constraint groups_link_key unique (link);
  end if;
end $$;

-- 2. The groups he teaches now. P becomes N; Year 9 gets the full KS3 set; Year 10 gets M and N.
update abity.groups set name = 'N' where name = 'P' and year in (9, 10, 11) and not exists (select 1 from abity.groups g2 where g2.year = abity.groups.year and g2.name = 'N');
insert into abity.groups (year, name, pw, course, teacher_id)
select y, n, encode(extensions.gen_random_bytes(8), 'hex'), 'ks3', (select id from abity.teachers where email = 'ceccles@mgs.kent.sch.uk')
from (values (9,'Q'),(9,'S'),(9,'U'),(9,'V'),(9,'W'),(9,'X')) v(y, n)
on conflict (year, name) do nothing;
insert into abity.groups (year, name, pw, course, teacher_id)
select y, n, encode(extensions.gen_random_bytes(8), 'hex'), 'gcse3', (select id from abity.teachers where email = t)
from (values (10,'M','ceccles@mgs.kent.sch.uk'),(10,'N','ojm@mgs.kent.sch.uk')) v(y, n, t)
on conflict (year, name) do nothing;

-- 3. Preps are now released lesson by lesson (ref = lesson id), not week by week
insert into abity.sent (group_id, kind, ref, at)
select s.group_id, 'prep', replace(s.ref, '-w1', '-l0' || l), s.at
from abity.sent s cross join (values ('1'), ('2')) x(l)
where s.kind = 'prep' and s.ref = 'y9-t1-w1'
on conflict do nothing;
delete from abity.sent where kind = 'prep' and ref ~ '-w[0-9]+$';

-- 4. Opening a class link
create or replace function public.site_link(p_code text) returns json language plpgsql security definer set search_path to '' as $$
declare g abity.groups; t text;
begin
  perform abity.tidy();
  if abity.limited('link') then return json_build_object('ok', false, 'wait', true); end if;
  select * into g from abity.groups where link = lower(trim(coalesce(p_code, ''))) and not hidden;
  if g.id is null then perform abity.fail('link'); return json_build_object('ok', false); end if;
  t := encode(extensions.gen_random_bytes(24), 'hex');
  insert into abity.tokens (token, group_id, pw_ver) values (t, g.id, g.pw_ver);
  return json_build_object('ok', true, 'token', t, 'year', g.year, 'group', g.name, 'course', g.course);
end $$;
revoke all on function public.site_link(text) from public;
grant execute on function public.site_link(text) to anon;

create or replace function abity.fail_max(p_kind text) returns int language sql immutable set search_path to '' as $$
  select case when p_kind in ('site', 'link') then 60 when p_kind like 'grp:%' then 15 else 10 end;
$$;

-- The group page needs the course (a Year 9 group can be KS3 or GCSE)
create or replace function public.site_state(p_token text) returns json language plpgsql security definer set search_path to '' as $$
declare g abity.groups;
begin
  g := abity.tok_group(p_token);
  if g.id is null then return json_build_object('ok', false); end if;
  return json_build_object('ok', true, 'year', g.year, 'group', g.name, 'course', g.course,
    'items', coalesce((select json_agg(json_build_object('item', i.item, 'term', i.term, 'title', i.title, 'sub', i.sub, 'href', i.href,
        'lessons', (select json_agg(json_build_object('lesson', l.lesson, 'title', l.title,
                     'open', s.group_id is not null, 'key', case when s.group_id is not null then l.key end) order by l.sort)
                    from abity.lessons l left join abity.switches s on s.group_id = g.id and s.item = l.item and s.lesson = l.lesson
                    where l.item = i.item)) order by i.term, i.sort)
      from abity.items i where i.year = g.year and g.course = 'ks3'), '[]'::json));
end $$;

-- 5. The old password front door is gone
drop function if exists public.site_gate(text);
drop function if exists public.site_groups(text, integer);
drop function if exists public.site_join(text, integer, text, text);

-- 6. Admin, cleaned up: no site or group passwords, no quick-question polls (the class board does that now)
create or replace function public.site_admin(p_pw text, p_action text, p_args jsonb default '{}'::jsonb) returns json language plpgsql security definer set search_path to '' as $$
declare a jsonb := coalesce(p_args, '{}'::jsonb); gid uuid;
begin
  if abity.limited() then return json_build_object('ok', false, 'wait', true); end if;
  if not abity.admin_ok(p_pw) then perform abity.fail(); return json_build_object('ok', false, 'auth', false); end if;

  if p_action = 'list' then
    return json_build_object('ok', true,
      'groups', coalesce((select json_agg(json_build_object('id', id, 'year', year, 'name', name, 'teacher_id', teacher_id, 'course', course, 'link', link)
          order by year, course, name) from abity.groups where not hidden), '[]'::json),
      'teachers', coalesce((select json_agg(json_build_object('id', id, 'name', name, 'email', email) order by created_at) from abity.teachers), '[]'::json),
      'sent', coalesce((select json_agg(json_build_object('group_id', group_id, 'kind', kind, 'ref', ref, 'at', at)) from abity.sent), '[]'::json),
      'items', coalesce((select json_agg(json_build_object('item', i.item, 'year', i.year, 'term', i.term, 'title', i.title, 'href', i.href,
          'lessons', (select json_agg(json_build_object('lesson', l.lesson, 'title', l.title) order by l.sort) from abity.lessons l where l.item = i.item))
          order by i.year, i.term, i.sort) from abity.items i), '[]'::json),
      'switches', coalesce((select json_agg(json_build_object('group_id', group_id, 'item', item, 'lesson', lesson)) from abity.switches), '[]'::json));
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
     where me.id = gid and s.group_id = g.id and g.year = me.year and g.course = 'ks3' and g.id <> gid and s.item = a->>'item';
    insert into abity.switches
      select g.id, s.item, s.lesson from abity.switches s, abity.groups g, abity.groups me
       where me.id = gid and s.group_id = gid and s.item = a->>'item' and g.year = me.year and g.course = 'ks3' and not g.hidden and g.id <> gid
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
revoke all on function public.site_admin(text, text, jsonb) from public;
grant execute on function public.site_admin(text, text, jsonb) to anon;

-- 7. Badges go by course, not year (a Year 9 GCSE group earns them too)
create or replace function public.site_badge(p_token text, p_badge text) returns json language plpgsql security definer set search_path to '' as $$
declare g abity.groups; isnew boolean;
begin
  g := abity.tok_group(p_token);
  if g.id is null or g.course = 'ks3' or p_badge not in ('hello','curious','f404','easter') then return json_build_object('ok', false); end if;
  isnew := abity.award(p_token, p_badge);
  return json_build_object('ok', true, 'new', isnew);
end $$;
