-- The KS3 class page shows touch typing when its homework switch is on in admin
create or replace function public.site_state(p_token text) returns json language plpgsql security definer set search_path to '' as $$
declare g abity.groups;
begin
  perform abity.sync_years();
  g := abity.tok_group(p_token);
  if g.id is null then return json_build_object('ok', false); end if;
  return json_build_object('ok', true, 'year', g.year, 'group', g.name, 'course', g.course, 'finished', g.finished is not null,
    'typing', coalesce((select json_agg(ref) from abity.sent where group_id = g.id and kind = 'hw' and ref like 'typing-%'), '[]'::json),
    'items', coalesce((select json_agg(json_build_object('item', i.item, 'year', i.year, 'term', i.term, 'title', i.title, 'sub', i.sub, 'href', i.href,
        'lessons', (select json_agg(json_build_object('lesson', l.lesson, 'title', l.title,
                     'open', s.group_id is not null, 'key', case when s.group_id is not null then l.key end) order by l.sort)
                    from abity.lessons l left join abity.switches s on s.group_id = g.id and s.item = l.item and s.lesson = l.lesson
                    where l.item = i.item)) order by i.year, i.term, i.sort)
      from abity.items i where (i.year = g.year and g.course = 'ks3')
         or (i.year < g.year and exists (select 1 from abity.switches w where w.group_id = g.id and w.item = i.item))), '[]'::json));
end $$;
