-- Finish later / Resume for worksheets (Dec 2026). A student picks a code and their worksheet answers and checks are
-- saved under it, with no name, for 14 days. On another device signed in to the SAME group they press Resume on the
-- class page and type the code. The row key is a one-way hash of group, worksheet and code, so the code itself is
-- never stored. A code belongs to the device that first saved it: another device can resume from it but not overwrite it.
-- Wrong codes are limited to 10 tries per device in 10 minutes.
create table if not exists abity.ws_saves (
  key text primary key,
  page text not null,
  dev text not null,
  data jsonb not null,
  at timestamptz not null default now()
);
alter table abity.ws_saves enable row level security;
revoke all on abity.ws_saves from public, anon, authenticated;

create or replace function abity.ws_save_key(g uuid, p_page text, p_code text) returns text language sql immutable set search_path to '' as $$
  select encode(sha256(convert_to(g::text || '|' || p_page || '|' || lower(regexp_replace(p_code, '\s+', '', 'g')), 'UTF8')), 'hex')
$$;

create or replace function public.site_ws_save(p_token text, p_page text, p_code text, p_data jsonb)
returns json language plpgsql security definer set search_path to '' as $$
declare g abity.groups; k text; d text; owner text; c text;
begin
  g := abity.tok_group(p_token);
  if g.id is null then return json_build_object('ok', false, 'reason', 'signin'); end if;
  c := lower(regexp_replace(coalesce(p_code, ''), '\s+', '', 'g'));
  if p_page !~ '^[a-z0-9-]{3,40}$' or c !~ '^[a-z0-9]{6,20}$' then return json_build_object('ok', false, 'reason', 'code'); end if;
  if length(p_data::text) > 300000 then return json_build_object('ok', false, 'reason', 'big'); end if;
  k := abity.ws_save_key(g.id, p_page, c);
  d := encode(sha256(convert_to(p_token, 'UTF8')), 'hex');
  select dev into owner from abity.ws_saves where key = k and at > now() - interval '14 days';
  if owner is not null and owner <> d then return json_build_object('ok', false, 'reason', 'taken'); end if;
  insert into abity.ws_saves (key, page, dev, data) values (k, p_page, d, p_data)
    on conflict (key) do update set dev = excluded.dev, data = excluded.data, at = now();
  if random() < 0.05 then delete from abity.ws_saves where at < now() - interval '14 days'; end if;
  return json_build_object('ok', true);
end $$;

create or replace function public.site_ws_load(p_token text, p_page text, p_code text)
returns json language plpgsql security definer set search_path to '' as $$
declare g abity.groups; r abity.ws_saves; c text;
begin
  g := abity.tok_group(p_token);
  if g.id is null then return json_build_object('ok', false, 'reason', 'signin'); end if;
  if not public.site_hw_rate('wsload:' || encode(sha256(convert_to(p_token, 'UTF8')), 'hex'), 10, 10) then
    return json_build_object('ok', false, 'reason', 'slow'); end if;
  c := lower(regexp_replace(coalesce(p_code, ''), '\s+', '', 'g'));
  if p_page !~ '^[a-z0-9-]{3,40}$' then return json_build_object('ok', false, 'reason', 'notfound'); end if;
  select * into r from abity.ws_saves where key = abity.ws_save_key(g.id, p_page, c) and at > now() - interval '14 days';
  if r.key is null then return json_build_object('ok', false, 'reason', 'notfound'); end if;
  return json_build_object('ok', true, 'data', r.data, 'at', r.at);
end $$;

revoke all on function abity.ws_save_key(uuid, text, text) from public, anon, authenticated;
revoke all on function public.site_ws_save(text, text, text, jsonb), public.site_ws_load(text, text, text) from public;
grant execute on function public.site_ws_save(text, text, text, jsonb), public.site_ws_load(text, text, text) to anon;
