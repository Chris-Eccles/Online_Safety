-- Remembered staff devices (4 Dec 2026). Logging in to admin once on a laptop gives it a key, so admin and the
-- class board open there without the password. Only a hash of the key is stored; keys last a year, Log out forgets
-- that device's key, and Settings can forget every device. Also puts back the class board's route through site_admin.

create table if not exists abity.staff_keys (
  hash text primary key,
  created_at timestamptz not null default now()
);
alter table abity.staff_keys enable row level security;
revoke all on abity.staff_keys from anon, authenticated;

create or replace function abity.admin_ok(p_pw text) returns boolean language sql stable security definer set search_path to '' as $$
  select case when coalesce(p_pw, '') like 'sk\_%'
    then exists (select 1 from abity.staff_keys where hash = encode(extensions.digest(p_pw, 'sha256'), 'hex') and created_at > now() - interval '1 year')
    else abity.pw_ok('admin_pw', p_pw) or abity.pw_ok('master_pw', p_pw) end;
$$;
revoke all on function abity.admin_ok(text) from public, anon, authenticated;

create or replace function public.site_admin(p_pw text, p_action text, p_args jsonb default '{}'::jsonb) returns json language plpgsql security definer set search_path to '' as $$
declare a jsonb := coalesce(p_args, '{}'::jsonb); gid uuid; k text;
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
  elsif p_action like 'board\_%' then
    return abity.board_admin(p_action, a);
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
