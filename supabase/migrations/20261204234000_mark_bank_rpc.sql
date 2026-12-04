-- Service-only access to the mark bank and the per-device check record (called by the ai-mark and hw-submit functions)
create or replace function public.site_mark_bank(p_page text)
returns jsonb language sql stable security definer set search_path to '' as $$
  select data from abity.mark_bank where page = p_page;
$$;
create or replace function public.site_ws_check(p_action text, p_key text, p_page text default null, p_qid text default null, p_result jsonb default null)
returns jsonb language plpgsql security definer set search_path to '' as $$
declare r abity.ws_checks;
begin
  if p_action = 'get' then
    select * into r from abity.ws_checks where key = p_key;
    if r.key is null then return null; end if;
    return jsonb_build_object('tries', r.tries, 'result', r.result);
  elsif p_action = 'put' then
    insert into abity.ws_checks (key, page, qid, result) values (p_key, p_page, p_qid, p_result)
      on conflict (key) do update set tries = abity.ws_checks.tries + 1, result = excluded.result, at = now();
    if random() < 0.02 then perform abity.ws_checks_tidy(); end if;
    return jsonb_build_object('ok', true);
  end if;
  return null;
end $$;
revoke all on function public.site_mark_bank(text) from public, anon, authenticated;
revoke all on function public.site_ws_check(text, text, text, text, jsonb) from public, anon, authenticated;
grant execute on function public.site_mark_bank(text) to service_role;
grant execute on function public.site_ws_check(text, text, text, text, jsonb) to service_role;
