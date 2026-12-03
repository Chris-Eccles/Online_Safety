-- KS4/5 group page and worksheet lock: what has been opened for this device's group.
-- Returns the group's course and the preps sent and worksheets opened (with when), plus whether a class board is live.
-- No personal data: the sign-in code only finds the group.
create or replace function public.site_course(p_token text) returns json language plpgsql security definer set search_path to '' as $$
declare g abity.groups;
begin
  g := abity.tok_group(p_token);
  if g.id is null then return json_build_object('ok', false); end if;
  return json_build_object('ok', true, 'year', g.year, 'group', g.name, 'course', g.course, 'demo', g.hidden,
    'opened', coalesce((select json_agg(json_build_object('kind', kind, 'ref', ref, 'at', at) order by at desc)
                        from abity.sent where group_id = g.id and kind in ('prep', 'ws')), '[]'::json),
    'board', exists (select 1 from abity.board_sessions where group_id = g.id and not ended and opened_at > now() - interval '3 hours'));
end $$;
revoke all on function public.site_course(text) from public;
grant execute on function public.site_course(text) to anon;
