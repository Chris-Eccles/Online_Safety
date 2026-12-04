-- Key Stage 5 (4 Dec 2026). Each A Level class is two learning groups, one per paper, so each paper has its own
-- teacher, class link and results: 12A1/12A2, 12C1/12C2 (Paper 1 Mr Martin, Paper 2 Mr Eccles) and 13B1/13B2 (both Mr Martin).
-- A homework can belong to one paper: then only that paper's groups can hand it in, and results go to that paper's teacher.

insert into abity.groups (year, name, pw, course, teacher_id)
select y, n, encode(extensions.gen_random_bytes(8), 'hex'), 'alevel', (select id from abity.teachers where email = t)
from (values (12,'A1','ojm@mgs.kent.sch.uk'),(12,'A2','ceccles@mgs.kent.sch.uk'),(12,'C1','ojm@mgs.kent.sch.uk'),(12,'C2','ceccles@mgs.kent.sch.uk'),
             (13,'B1','ojm@mgs.kent.sch.uk'),(13,'B2','ojm@mgs.kent.sch.uk')) v(y, n, t)
on conflict (year, name) do nothing;

alter table abity.homeworks add column if not exists paper int check (paper in (1, 2));

create or replace function abity.hw_groups(p_hw uuid) returns json language sql stable security definer set search_path to '' as $$
  select coalesce(json_agg(json_build_object('year', g.year, 'name', g.name,
           'email', coalesce(t.email, (select v from abity.config where k = 'teacher_email'))) order by g.year, g.name), '[]'::json)
  from abity.homeworks h join abity.groups g on (h.course is not null and g.course = h.course) or (h.course is null and g.year = h.year)
  left join abity.teachers t on t.id = g.teacher_id
  where h.id = p_hw and (not g.hidden or g.name = 'DEMO')
    and (h.paper is null or g.course <> 'alevel' or right(g.name, 1) = h.paper::text);
$$;

create or replace function abity.hw_admin(p_action text, a jsonb) returns json language plpgsql security definer set search_path to '' as $function$
declare c text; alphabet text := 'abcdefghjkmnpqrstuvwxyz23456789'; i int;
begin
  delete from abity.hw_pending where at < now() - interval '7 days';
  if p_action = 'hw_list' then
    return json_build_object('ok', true, 'homeworks', coalesce((select json_agg(json_build_object('id', h.id, 'code', h.code, 'year', h.year,
      'title', h.title, 'spec', h.spec, 'total', h.total, 'open', h.open, 'created_at', h.created_at, 'course', h.course, 'sow_id', h.sow_id, 'paper', h.paper,
      'submitted', (select count(*) from abity.hw_receipts r where r.hw_id = h.id
                      and not exists (select 1 from abity.hw_pending p where p.hw_id = h.id and p.hash = r.hash)),
      'awaiting', (select count(*) from abity.hw_pending p where p.hw_id = h.id)) order by h.created_at desc) from abity.homeworks h), '[]'::json),
      'email', (select v from abity.config where k = 'teacher_email'),
      'ai', json_build_object('today', coalesce((select round(neurons) from abity.ai_usage where day = (now() at time zone 'utc')::date), 0),
        'days', coalesce((select json_agg(json_build_object('day', day, 'neurons', round(neurons), 'requests', requests) order by day desc)
                 from abity.ai_usage where day > (now() at time zone 'utc')::date - 14), '[]'::json)));
  elsif p_action = 'hw_get' then
    return json_build_object('ok', true, 'homework', (select json_build_object('id', id, 'code', code, 'year', year, 'title', title, 'source', source, 'data', data, 'course', course, 'sow_id', sow_id, 'paper', paper) from abity.homeworks where id = (a->>'id')::uuid));
  elsif p_action = 'hw_save' then
    if a->>'id' is not null and a->>'id' <> '' then
      update abity.homeworks set year = (a->>'year')::int, title = a->>'title', spec = coalesce(a->>'spec',''), source = a->>'source',
        data = a->'data', student = a->'student', total = (a->>'total')::int, course = nullif(a->>'course',''), sow_id = nullif(a->>'sow_id',''), paper = nullif(a->>'paper','')::int where id = (a->>'id')::uuid;
      return json_build_object('ok', true);
    end if;
    loop
      c := ''; for i in 1..8 loop c := c || substr(alphabet, 1 + floor(random() * length(alphabet))::int, 1); end loop;
      exit when not exists (select 1 from abity.homeworks where code = c);
    end loop;
    insert into abity.homeworks (code, year, title, spec, source, data, student, total, course, sow_id, paper)
      values (c, (a->>'year')::int, a->>'title', coalesce(a->>'spec',''), a->>'source', a->'data', a->'student', (a->>'total')::int, nullif(a->>'course',''), nullif(a->>'sow_id',''), nullif(a->>'paper','')::int);
    return json_build_object('ok', true, 'code', c);
  elsif p_action = 'hw_open' then
    update abity.homeworks set open = (a->>'on')::boolean where id = (a->>'id')::uuid;
    return json_build_object('ok', true);
  elsif p_action = 'hw_delete' then
    delete from abity.homeworks where id = (a->>'id')::uuid;
    return json_build_object('ok', true);
  elsif p_action = 'hw_reset' then
    delete from abity.hw_pending where hw_id = (a->>'id')::uuid;
    delete from abity.hw_receipts where hw_id = (a->>'id')::uuid;
    return json_build_object('ok', true);
  elsif p_action = 'teacher_email' then
    if coalesce(a->>'email','') !~* '^[^@\s]+@mgs\.kent\.sch\.uk$' then
      return json_build_object('ok', false, 'error', 'Use a school address ending @mgs.kent.sch.uk.');
    end if;
    update abity.config set v = lower(trim(a->>'email')) where k = 'teacher_email';
    return json_build_object('ok', true);
  end if;
  return null;
end $function$;
