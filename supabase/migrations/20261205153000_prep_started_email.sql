-- Prep progress emails gain a 10% "started" milestone alongside 75% and 100%.
alter table abity.prep_notes drop constraint if exists prep_notes_level_check;
alter table abity.prep_notes add constraint prep_notes_level_check check (level in (10, 75, 100));

create or replace function public.site_prep_note(p_token text, p_page text, p_level int) returns json
language plpgsql security definer set search_path to '' as $$
declare g abity.groups; em text; n int;
begin
  g := abity.tok_group(p_token);
  if g.id is null then return json_build_object('ok', false, 'signin', true); end if;
  if p_page !~ '^[a-z0-9-]{3,40}$' or p_level not in (10, 75, 100) then return json_build_object('ok', false); end if;
  select count(*) into n from abity.prep_notes where token = p_token and at > now() - interval '1 hour';
  if n >= 12 then return json_build_object('ok', false, 'wait', true); end if;
  insert into abity.prep_notes (token, page, level) values (p_token, p_page, p_level) on conflict do nothing;
  if not found then return json_build_object('ok', false, 'dup', true); end if;
  select coalesce(t.email, (select v from abity.config where k = 'teacher_email')) into em
    from abity.groups x left join abity.teachers t on t.id = x.teacher_id where x.id = g.id;
  return json_build_object('ok', true, 'email', em, 'year', g.year, 'group', g.name, 'demo', g.hidden);
end $$;
