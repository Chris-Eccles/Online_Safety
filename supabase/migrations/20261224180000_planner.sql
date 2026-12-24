-- Teacher planner (/planner). One small row per thing a teacher adds, so a phone and a laptop never overwrite each other.
-- Kinds: tt (timetable cell), slot (a dated lesson: note, missed, changed), event, todo, set (term dates, Week A/B, times).
-- Staff only, behind the admin password or a remembered laptop. Not for student names or data.
create table if not exists abity.planner (
  teacher_id uuid not null references abity.teachers (id) on delete cascade,
  kind text not null check (kind in ('tt', 'slot', 'event', 'todo', 'set')),
  key text not null check (length(key) between 1 and 60),
  val jsonb not null check (length(val::text) <= 6000),
  updated_at timestamptz not null default now(),
  primary key (teacher_id, kind, key)
);
alter table abity.planner enable row level security;
revoke all on abity.planner from public, anon, authenticated;

create or replace function public.site_planner(p_pw text, p_action text, p_args jsonb default '{}'::jsonb) returns json
language plpgsql security definer set search_path to '' as $$
declare a jsonb := coalesce(p_args, '{}'::jsonb); tid uuid; c jsonb;
begin
  if abity.limited() then return json_build_object('ok', false, 'wait', true); end if;
  if not abity.admin_ok(p_pw) then perform abity.fail(); return json_build_object('ok', false, 'auth', false); end if;
  select id into tid from abity.teachers where id = nullif(a->>'teacher_id', '')::uuid;
  if tid is null then return json_build_object('ok', false, 'error', 'Teacher not found.'); end if;

  if p_action = 'get' then
    return json_build_object('ok', true, 'rows', coalesce((select json_agg(json_build_array(kind, key, val)) from abity.planner where teacher_id = tid), '[]'::json));
  elsif p_action = 'set' then
    if jsonb_typeof(a->'changes') is distinct from 'array' or jsonb_array_length(a->'changes') > 300 then
      return json_build_object('ok', false, 'error', 'Too many changes at once.');
    end if;
    for c in select x from jsonb_array_elements(a->'changes') x loop
      if c->'val' is null or c->'val' = 'null'::jsonb then
        delete from abity.planner where teacher_id = tid and kind = c->>'kind' and key = c->>'key';
      else
        insert into abity.planner (teacher_id, kind, key, val) values (tid, c->>'kind', c->>'key', c->'val')
          on conflict (teacher_id, kind, key) do update set val = excluded.val, updated_at = now();
      end if;
    end loop;
    if (select count(*) from abity.planner where teacher_id = tid) > 8000 then raise exception 'planner full'; end if;
    return json_build_object('ok', true);
  end if;
  return json_build_object('ok', false, 'error', 'unknown action');
end $$;
revoke all on function public.site_planner(text, text, jsonb) from public, authenticated;
grant execute on function public.site_planner(text, text, jsonb) to anon;
