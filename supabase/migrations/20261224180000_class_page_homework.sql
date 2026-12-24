-- The class page lists the homework set to the class (Admin "Set" switch)
create or replace function public.site_course(p_token text)
 returns json language plpgsql security definer set search_path to '' as $function$
declare g abity.groups;
begin
  g := abity.tok_group(p_token);
  if g.id is null then return json_build_object('ok', false); end if;
  return json_build_object('ok', true, 'year', g.year, 'group', g.name, 'course', g.course, 'demo', g.hidden,
    'opened', coalesce((select json_agg(json_build_object('kind', kind, 'ref', ref, 'at', at) order by at desc)
                        from abity.sent where group_id = g.id and kind in ('prep', 'ws')), '[]'::json),
    'homework', coalesce((select json_agg(json_build_object('code', h.code, 'title', h.title, 'total', h.total, 'at', s.at) order by s.at desc, h.title)
                        from abity.sent s join abity.homeworks h on h.id::text = s.ref
                        where s.group_id = g.id and s.kind = 'hw' and h.open), '[]'::json),
    'board', exists (select 1 from abity.board_sessions where group_id = g.id and not ended and opened_at > now() - interval '3 hours'));
end $function$;
