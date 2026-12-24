-- Learning objective tracker (teacher only). NOT APPLIED YET: applies after Chris's go-ahead and the privacy notice is merged.
-- Names never reach this database in readable form: the teacher's browser encrypts them (gcse/lo-crypto.js) and
-- sends a pupil code made with a key only the teacher's passphrase can make.
-- Each group's tracker salt is stored here (not secret). Everything is deleted each 31 August (see lo_clear_year).

create table if not exists abity.lo_settings (
  group_id uuid primary key references abity.groups(id) on delete cascade,
  salt text not null,                       -- base64, 16 random bytes; with the passphrase it makes the keys
  created_at timestamptz not null default now()
);

create table if not exists abity.lo_progress (
  group_id uuid not null references abity.groups(id) on delete cascade,
  lesson text not null,                     -- the worksheet page id, e.g. "a12-t2-l11"
  pupil_code text not null check (pupil_code ~ '^[0-9a-f]{32}$'),
  name_enc text not null check (length(name_enc) <= 200),  -- base64(iv + AES-GCM ciphertext) of the name
  objectives jsonb not null default '[]'::jsonb,           -- ["met", "met with help", "not yet"] in objective order
  last_at timestamptz not null default now(),
  primary key (group_id, lesson, pupil_code)
);

-- Nobody reads or writes these tables directly. Access goes through the functions below, which the site calls
-- with the teacher's key (same pattern as the board functions).
alter table abity.lo_settings enable row level security;
alter table abity.lo_progress enable row level security;
revoke all on abity.lo_settings, abity.lo_progress from public, anon, authenticated;

-- Each save replaces that pupil's status for the lesson
create or replace function abity.lo_save(p_group uuid, p_lesson text, p_code text, p_name_enc text, p_objectives jsonb)
returns void language sql security definer set search_path to '' as $$
  insert into abity.lo_progress (group_id, lesson, pupil_code, name_enc, objectives, last_at)
  values (p_group, p_lesson, p_code, p_name_enc, p_objectives, now())
  on conflict (group_id, lesson, pupil_code)
  do update set name_enc = excluded.name_enc, objectives = excluded.objectives, last_at = excluded.last_at;
$$;

-- Each year, everything is deleted. Run each 31 August (pg_cron job to be added once pg_cron is confirmed on the project).
create or replace function abity.lo_clear_year() returns void language sql security definer set search_path to '' as $$
  delete from abity.lo_progress;
  delete from abity.lo_settings;
$$;

revoke all on function abity.lo_save(uuid, text, text, text, jsonb), abity.lo_clear_year() from public, anon, authenticated;
