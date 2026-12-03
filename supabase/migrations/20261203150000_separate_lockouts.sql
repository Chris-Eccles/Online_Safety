-- Separate lockouts. The whole school reaches the site from one internet address, so a single shared count of
-- wrong passwords meant 10 student mistakes in 15 minutes locked out every student and the admin too.
-- Wrong passwords are now counted in separate buckets per address:
--   'site'          the shared student site password      60 wrong tries per 15 minutes
--   'grp:<group id>' one learning group's password         15 wrong tries per 15 minutes (one class can't lock another)
--   'admin'         admin / master password                10 wrong tries per 15 minutes (students' mistakes never count here)

alter table abity.fails add column if not exists kind text not null default 'admin';
create index if not exists fails_ip_kind_at on abity.fails (ip_hash, kind, at);
-- Clear today's mixed-up count so nobody stays locked out by the old rule
delete from abity.fails;

create or replace function abity.fail_max(p_kind text) returns int language sql immutable set search_path to '' as $$
  select case when p_kind = 'site' then 60 when p_kind like 'grp:%' then 15 else 10 end;
$$;

create or replace function abity.limited(p_kind text) returns boolean language sql security definer set search_path to '' as $$
  select count(*) >= abity.fail_max(p_kind) from abity.fails
   where ip_hash = abity.ip_hash() and kind = p_kind and at > now() - interval '15 minutes';
$$;

create or replace function abity.fail(p_kind text) returns void language sql security definer set search_path to '' as $$
  delete from abity.fails where at < now() - interval '15 minutes';
  insert into abity.fails (ip_hash, kind) values (abity.ip_hash(), p_kind);
$$;

-- The old no-argument versions are only used by site_admin now: they mean the admin bucket
create or replace function abity.limited() returns boolean language sql security definer set search_path to '' as $$
  select abity.limited('admin');
$$;
create or replace function abity.fail() returns void language sql security definer set search_path to '' as $$
  select abity.fail('admin');
$$;

create or replace function public.site_gate(p_pw text)
returns json language plpgsql security definer set search_path to '' as $$
begin
  perform abity.tidy();
  if abity.limited('site') then return json_build_object('ok', false, 'wait', true); end if;
  if abity.pw_ok('site_pw', lower(trim(p_pw))) then return json_build_object('ok', true); end if;
  perform abity.fail('site'); return json_build_object('ok', false);
end $$;

-- Returns the group names, null for a wrong site password, or {"wait": true} while that address is locked out
-- (so a student who already typed the right password isn't sent back to the start)
create or replace function public.site_groups(p_pw text, p_year integer)
returns json language plpgsql security definer set search_path to '' as $$
begin
  if abity.limited('site') then return json_build_object('wait', true); end if;
  if not abity.pw_ok('site_pw', lower(trim(p_pw))) then perform abity.fail('site'); return null; end if;
  return coalesce((select json_agg(name order by name) from abity.groups where year = p_year and not hidden), '[]'::json);
end $$;

create or replace function public.site_join(p_pw text, p_year integer, p_group text, p_gpw text)
returns json language plpgsql security definer set search_path to '' as $$
declare g abity.groups; t text; k text;
begin
  if abity.limited('site') then return json_build_object('ok', false, 'wait', true); end if;
  if not abity.pw_ok('site_pw', lower(trim(p_pw))) then perform abity.fail('site'); return json_build_object('ok', false); end if;
  select * into g from abity.groups where year = p_year and name = p_group;
  if g.id is null then return json_build_object('ok', false); end if;
  k := 'grp:' || g.id::text;
  if abity.limited(k) then return json_build_object('ok', false, 'wait', true); end if;
  if lower(trim(p_gpw)) <> lower(g.pw) then perform abity.fail(k); return json_build_object('ok', false); end if;
  t := encode(extensions.gen_random_bytes(24), 'hex');
  insert into abity.tokens (token, group_id, pw_ver) values (t, g.id, g.pw_ver);
  return json_build_object('ok', true, 'token', t, 'year', g.year, 'group', g.name);
end $$;

revoke all on function abity.fail_max(text), abity.limited(text), abity.fail(text) from public, anon, authenticated;
