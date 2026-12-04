-- Prep progress emails: when a student reaches 75% and then 100% of a prep page's XP, the prep-done edge function
-- emails the group's teacher (name, class, prep, progress). The email is the record; the website keeps no name.
-- All it keeps is which sign-in code has already triggered the 75% and 100% emails for a prep, so each is sent once.
-- Those rows go with the sign-in code (and so always by 1 August).

create table if not exists abity.prep_notes (
  token text not null references abity.tokens(token) on delete cascade,
  page text not null check (page ~ '^[a-z0-9-]{3,40}$'),
  level int not null check (level in (75, 100)),
  at timestamptz not null default now(),
  primary key (token, page, level)
);
alter table abity.prep_notes enable row level security;
revoke all on abity.prep_notes from anon, authenticated;

-- Called by the prep-done edge function only. Records the milestone once and returns who to email.
-- At most 8 milestones per device an hour, so a student can't flood the teacher's inbox.
create or replace function public.site_prep_note(p_token text, p_page text, p_level int) returns json
language plpgsql security definer set search_path to '' as $$
declare g abity.groups; em text; n int;
begin
  g := abity.tok_group(p_token);
  if g.id is null then return json_build_object('ok', false, 'signin', true); end if;
  if p_page !~ '^[a-z0-9-]{3,40}$' or p_level not in (75, 100) then return json_build_object('ok', false); end if;
  select count(*) into n from abity.prep_notes where token = p_token and at > now() - interval '1 hour';
  if n >= 8 then return json_build_object('ok', false, 'wait', true); end if;
  insert into abity.prep_notes (token, page, level) values (p_token, p_page, p_level) on conflict do nothing;
  if not found then return json_build_object('ok', false, 'dup', true); end if;
  select coalesce(t.email, (select v from abity.config where k = 'teacher_email')) into em
    from abity.groups x left join abity.teachers t on t.id = x.teacher_id where x.id = g.id;
  return json_build_object('ok', true, 'email', em, 'year', g.year, 'group', g.name, 'demo', g.hidden);
end $$;
-- If the email can't be sent, the edge function takes the milestone back so the next try sends it
create or replace function public.site_prep_unnote(p_token text, p_page text, p_level int) returns void
language sql security definer set search_path to '' as $$
  delete from abity.prep_notes where token = p_token and page = p_page and level = p_level;
$$;
revoke all on function public.site_prep_note(text, text, int), public.site_prep_unnote(text, text, int) from public, anon, authenticated;
grant execute on function public.site_prep_note(text, text, int), public.site_prep_unnote(text, text, int) to service_role;
