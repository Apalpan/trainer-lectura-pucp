create schema if not exists trainer_lectura_private;
revoke all on schema trainer_lectura_private from public, anon, authenticated;

create or replace function trainer_lectura_private.set_updated_at()
returns trigger
language plpgsql
set search_path = ''
as $$
begin
  new.updated_at = now();
  return new;
end;
$$;

revoke execute on function trainer_lectura_private.set_updated_at() from public, anon, authenticated;

create table if not exists public.tl_profiles (
  user_id uuid primary key references auth.users(id) on delete cascade,
  username text not null unique check (username = lower(username) and username ~ '^[a-z0-9_]{3,32}$'),
  display_name text not null check (char_length(display_name) between 2 and 80),
  account_role text not null default 'learner' check (account_role in ('learner', 'content_reviewer', 'admin')),
  timezone text not null default 'America/Lima',
  preferences jsonb not null default '{}'::jsonb check (jsonb_typeof(preferences) = 'object'),
  created_at timestamptz not null default now(),
  updated_at timestamptz not null default now()
);

create table if not exists public.tl_user_state (
  user_id uuid primary key references auth.users(id) on delete cascade,
  state jsonb not null default '{}'::jsonb check (jsonb_typeof(state) = 'object'),
  state_version integer not null default 2 check (state_version > 0),
  client_updated_at timestamptz,
  updated_at timestamptz not null default now()
);

create table if not exists public.tl_sessions (
  user_id uuid not null references auth.users(id) on delete cascade,
  id text not null check (char_length(id) between 8 and 120),
  mode text not null check (mode in ('daily', 'training', 'review', 'simulation', 'skill', 'mirror', 'legacy')),
  label text not null check (char_length(label) between 1 and 120),
  status text not null default 'completed' check (status in ('active', 'paused', 'completed', 'abandoned')),
  seed bigint,
  bank_version text not null default '2026-09-09',
  exercise_order text[] not null default '{}'::text[],
  response_count integer not null default 0 check (response_count >= 0),
  correct_count integer not null default 0 check (correct_count >= 0),
  within_target_count integer not null default 0 check (within_target_count >= 0),
  median_seconds integer check (median_seconds is null or median_seconds >= 0),
  new_count integer not null default 0 check (new_count >= 0),
  weak_skill text,
  started_at timestamptz not null,
  completed_at timestamptz,
  created_at timestamptz not null default now(),
  updated_at timestamptz not null default now(),
  primary key (user_id, id),
  check (correct_count <= response_count),
  check (within_target_count <= response_count)
);

create table if not exists public.tl_attempts (
  user_id uuid not null references auth.users(id) on delete cascade,
  id text not null check (char_length(id) between 8 and 220),
  session_id text not null check (char_length(session_id) between 1 and 120),
  exercise_id text not null check (char_length(exercise_id) between 3 and 80),
  mode text not null default 'training',
  option_id text not null check (char_length(option_id) between 1 and 16),
  skill text not null,
  topic text not null,
  stars smallint not null check (stars between 1 and 5),
  seconds integer not null check (seconds between 1 and 3600),
  target_seconds integer not null check (target_seconds between 15 and 600),
  correct boolean not null,
  within_target boolean not null,
  first_seen boolean not null default false,
  trap text,
  attempted_at timestamptz not null,
  created_at timestamptz not null default now(),
  primary key (user_id, id)
);

create table if not exists public.tl_exercise_state (
  user_id uuid not null references auth.users(id) on delete cascade,
  exercise_id text not null check (char_length(exercise_id) between 3 and 80),
  seen_count integer not null default 0 check (seen_count >= 0),
  correct_count integer not null default 0 check (correct_count between 0 and seen_count),
  last_at timestamptz,
  review_stage smallint not null default 0 check (review_stage between 0 and 3),
  due_at timestamptz,
  last_wrong_at timestamptz,
  updated_at timestamptz not null default now(),
  primary key (user_id, exercise_id)
);

create table if not exists public.tl_recommendations (
  id uuid primary key default gen_random_uuid(),
  user_id uuid not null references auth.users(id) on delete cascade,
  session_id text,
  moment text not null check (moment in ('home', 'feedback', 'summary', 'next_session')),
  recommendation_id text not null,
  reason_codes text[] not null default '{}'::text[],
  reason_text text not null,
  skill text,
  payload jsonb not null default '{}'::jsonb check (jsonb_typeof(payload) = 'object'),
  rule_version text not null default 'adaptive-v1',
  acted_at timestamptz,
  created_at timestamptz not null default now()
);

create table if not exists public.tl_assistant_events (
  id uuid primary key default gen_random_uuid(),
  user_id uuid not null references auth.users(id) on delete cascade,
  session_id text,
  exercise_id text,
  intent text not null check (intent in ('hint', 'explain', 'strategy', 'summary')),
  request_summary jsonb not null default '{}'::jsonb check (jsonb_typeof(request_summary) = 'object'),
  response_text text not null,
  action_text text,
  source text not null check (source in ('openai', 'deterministic_fallback')),
  model text,
  latency_ms integer check (latency_ms is null or latency_ms >= 0),
  input_tokens integer check (input_tokens is null or input_tokens >= 0),
  output_tokens integer check (output_tokens is null or output_tokens >= 0),
  created_at timestamptz not null default now()
);

create table if not exists public.tl_content_imports (
  id uuid primary key default gen_random_uuid(),
  user_id uuid not null references auth.users(id) on delete cascade,
  file_name text not null check (file_name ~* '\\.md$' and char_length(file_name) between 4 and 180),
  storage_path text not null unique,
  sha256 text not null check (sha256 ~ '^[a-f0-9]{64}$'),
  byte_size integer not null check (byte_size between 1 and 204800),
  title text not null,
  language text not null default 'es',
  topics text[] not null default '{}'::text[],
  skills text[] not null default '{}'::text[],
  rights_declaration text not null,
  preprocessed_by_ai boolean not null,
  status text not null check (status in ('validated', 'generating', 'review_required', 'ready_without_ai', 'rejected', 'failed')),
  validation jsonb not null default '{}'::jsonb check (jsonb_typeof(validation) = 'object'),
  error_code text,
  created_at timestamptz not null default now(),
  updated_at timestamptz not null default now(),
  unique (user_id, sha256)
);

create table if not exists public.tl_exercise_drafts (
  id uuid primary key default gen_random_uuid(),
  user_id uuid not null references auth.users(id) on delete cascade,
  import_id uuid not null references public.tl_content_imports(id) on delete cascade,
  ordinal smallint not null check (ordinal between 1 and 20),
  payload jsonb not null check (jsonb_typeof(payload) = 'object'),
  validation jsonb not null default '{}'::jsonb check (jsonb_typeof(validation) = 'object'),
  status text not null default 'needs_review' check (status in ('needs_review', 'approved', 'rejected')),
  reviewer_note text,
  model text,
  created_at timestamptz not null default now(),
  updated_at timestamptz not null default now(),
  unique (import_id, ordinal)
);

create index if not exists tl_sessions_user_completed_idx on public.tl_sessions (user_id, completed_at desc);
create index if not exists tl_attempts_user_attempted_idx on public.tl_attempts (user_id, attempted_at desc);
create index if not exists tl_attempts_user_skill_attempted_idx on public.tl_attempts (user_id, skill, attempted_at desc);
create index if not exists tl_attempts_user_trap_attempted_idx on public.tl_attempts (user_id, trap, attempted_at desc) where trap is not null;
create index if not exists tl_exercise_state_user_due_idx on public.tl_exercise_state (user_id, due_at) where due_at is not null;
create index if not exists tl_recommendations_user_created_idx on public.tl_recommendations (user_id, created_at desc);
create index if not exists tl_assistant_events_user_created_idx on public.tl_assistant_events (user_id, created_at desc);
create index if not exists tl_content_imports_user_created_idx on public.tl_content_imports (user_id, created_at desc);
create index if not exists tl_exercise_drafts_user_import_idx on public.tl_exercise_drafts (user_id, import_id);

drop trigger if exists tl_profiles_updated_at on public.tl_profiles;
create trigger tl_profiles_updated_at before update on public.tl_profiles for each row execute function trainer_lectura_private.set_updated_at();
drop trigger if exists tl_user_state_updated_at on public.tl_user_state;
create trigger tl_user_state_updated_at before update on public.tl_user_state for each row execute function trainer_lectura_private.set_updated_at();
drop trigger if exists tl_sessions_updated_at on public.tl_sessions;
create trigger tl_sessions_updated_at before update on public.tl_sessions for each row execute function trainer_lectura_private.set_updated_at();
drop trigger if exists tl_exercise_state_updated_at on public.tl_exercise_state;
create trigger tl_exercise_state_updated_at before update on public.tl_exercise_state for each row execute function trainer_lectura_private.set_updated_at();
drop trigger if exists tl_content_imports_updated_at on public.tl_content_imports;
create trigger tl_content_imports_updated_at before update on public.tl_content_imports for each row execute function trainer_lectura_private.set_updated_at();
drop trigger if exists tl_exercise_drafts_updated_at on public.tl_exercise_drafts;
create trigger tl_exercise_drafts_updated_at before update on public.tl_exercise_drafts for each row execute function trainer_lectura_private.set_updated_at();

create or replace function trainer_lectura_private.handle_new_user()
returns trigger
language plpgsql
security definer
set search_path = ''
as $$
declare
  requested_username text;
  requested_name text;
  requested_role text;
begin
  requested_username := lower(coalesce(nullif(new.raw_app_meta_data ->> 'username', ''), split_part(new.email, '@', 1)));
  requested_name := coalesce(nullif(new.raw_user_meta_data ->> 'display_name', ''), initcap(requested_username));
  requested_role := coalesce(nullif(new.raw_app_meta_data ->> 'account_role', ''), 'learner');
  if requested_role not in ('learner', 'content_reviewer', 'admin') then
    requested_role := 'learner';
  end if;
  insert into public.tl_profiles (user_id, username, display_name, account_role)
  values (new.id, requested_username, requested_name, requested_role)
  on conflict (user_id) do nothing;
  insert into public.tl_user_state (user_id)
  values (new.id)
  on conflict (user_id) do nothing;
  return new;
end;
$$;

revoke execute on function trainer_lectura_private.handle_new_user() from public, anon, authenticated;
drop trigger if exists tl_on_auth_user_created on auth.users;
create trigger tl_on_auth_user_created
after insert on auth.users
for each row execute function trainer_lectura_private.handle_new_user();

alter table public.tl_profiles enable row level security;
alter table public.tl_user_state enable row level security;
alter table public.tl_sessions enable row level security;
alter table public.tl_attempts enable row level security;
alter table public.tl_exercise_state enable row level security;
alter table public.tl_recommendations enable row level security;
alter table public.tl_assistant_events enable row level security;
alter table public.tl_content_imports enable row level security;
alter table public.tl_exercise_drafts enable row level security;

revoke all on public.tl_profiles, public.tl_user_state, public.tl_sessions, public.tl_attempts,
  public.tl_exercise_state, public.tl_recommendations, public.tl_assistant_events,
  public.tl_content_imports, public.tl_exercise_drafts from anon, authenticated;

grant usage on schema public to authenticated;
grant select on public.tl_profiles, public.tl_user_state, public.tl_sessions, public.tl_attempts,
  public.tl_exercise_state, public.tl_recommendations, public.tl_assistant_events,
  public.tl_content_imports, public.tl_exercise_drafts to authenticated;
grant update (display_name, timezone, preferences, updated_at) on public.tl_profiles to authenticated;
grant insert, update on public.tl_user_state, public.tl_sessions, public.tl_exercise_state, public.tl_recommendations to authenticated;
grant insert on public.tl_attempts to authenticated;
grant update (status, reviewer_note, updated_at) on public.tl_exercise_drafts to authenticated;

drop policy if exists tl_profiles_select_own on public.tl_profiles;
create policy tl_profiles_select_own on public.tl_profiles for select to authenticated using ((select auth.uid()) = user_id);
drop policy if exists tl_profiles_update_own on public.tl_profiles;
create policy tl_profiles_update_own on public.tl_profiles for update to authenticated
using ((select auth.uid()) = user_id) with check ((select auth.uid()) = user_id);

drop policy if exists tl_user_state_select_own on public.tl_user_state;
create policy tl_user_state_select_own on public.tl_user_state for select to authenticated using ((select auth.uid()) = user_id);
drop policy if exists tl_user_state_insert_own on public.tl_user_state;
create policy tl_user_state_insert_own on public.tl_user_state for insert to authenticated with check ((select auth.uid()) = user_id);
drop policy if exists tl_user_state_update_own on public.tl_user_state;
create policy tl_user_state_update_own on public.tl_user_state for update to authenticated
using ((select auth.uid()) = user_id) with check ((select auth.uid()) = user_id);

drop policy if exists tl_sessions_select_own on public.tl_sessions;
create policy tl_sessions_select_own on public.tl_sessions for select to authenticated using ((select auth.uid()) = user_id);
drop policy if exists tl_sessions_insert_own on public.tl_sessions;
create policy tl_sessions_insert_own on public.tl_sessions for insert to authenticated with check ((select auth.uid()) = user_id);
drop policy if exists tl_sessions_update_own on public.tl_sessions;
create policy tl_sessions_update_own on public.tl_sessions for update to authenticated
using ((select auth.uid()) = user_id) with check ((select auth.uid()) = user_id);

drop policy if exists tl_attempts_select_own on public.tl_attempts;
create policy tl_attempts_select_own on public.tl_attempts for select to authenticated using ((select auth.uid()) = user_id);
drop policy if exists tl_attempts_insert_own on public.tl_attempts;
create policy tl_attempts_insert_own on public.tl_attempts for insert to authenticated with check ((select auth.uid()) = user_id);

drop policy if exists tl_exercise_state_select_own on public.tl_exercise_state;
create policy tl_exercise_state_select_own on public.tl_exercise_state for select to authenticated using ((select auth.uid()) = user_id);
drop policy if exists tl_exercise_state_insert_own on public.tl_exercise_state;
create policy tl_exercise_state_insert_own on public.tl_exercise_state for insert to authenticated with check ((select auth.uid()) = user_id);
drop policy if exists tl_exercise_state_update_own on public.tl_exercise_state;
create policy tl_exercise_state_update_own on public.tl_exercise_state for update to authenticated
using ((select auth.uid()) = user_id) with check ((select auth.uid()) = user_id);

drop policy if exists tl_recommendations_select_own on public.tl_recommendations;
create policy tl_recommendations_select_own on public.tl_recommendations for select to authenticated using ((select auth.uid()) = user_id);
drop policy if exists tl_recommendations_insert_own on public.tl_recommendations;
create policy tl_recommendations_insert_own on public.tl_recommendations for insert to authenticated with check ((select auth.uid()) = user_id);
drop policy if exists tl_recommendations_update_own on public.tl_recommendations;
create policy tl_recommendations_update_own on public.tl_recommendations for update to authenticated
using ((select auth.uid()) = user_id) with check ((select auth.uid()) = user_id);

drop policy if exists tl_assistant_events_select_own on public.tl_assistant_events;
create policy tl_assistant_events_select_own on public.tl_assistant_events for select to authenticated using ((select auth.uid()) = user_id);
drop policy if exists tl_content_imports_select_own on public.tl_content_imports;
create policy tl_content_imports_select_own on public.tl_content_imports for select to authenticated using ((select auth.uid()) = user_id);
drop policy if exists tl_exercise_drafts_select_own on public.tl_exercise_drafts;
create policy tl_exercise_drafts_select_own on public.tl_exercise_drafts for select to authenticated using ((select auth.uid()) = user_id);
drop policy if exists tl_exercise_drafts_review_own on public.tl_exercise_drafts;
create policy tl_exercise_drafts_review_own on public.tl_exercise_drafts for update to authenticated
using (
  (select auth.uid()) = user_id
  and exists (
    select 1 from public.tl_profiles p
    where p.user_id = (select auth.uid()) and p.account_role in ('content_reviewer', 'admin')
  )
)
with check ((select auth.uid()) = user_id and status in ('needs_review', 'approved', 'rejected'));

insert into storage.buckets (id, name, public, file_size_limit, allowed_mime_types)
values ('trainer-source-md', 'trainer-source-md', false, 204800, array['text/markdown', 'text/plain'])
on conflict (id) do update set
  public = excluded.public,
  file_size_limit = excluded.file_size_limit,
  allowed_mime_types = excluded.allowed_mime_types;

drop policy if exists tl_source_md_read_own on storage.objects;
create policy tl_source_md_read_own on storage.objects for select to authenticated
using (
  bucket_id = 'trainer-source-md'
  and (storage.foldername(name))[1] = (select auth.uid())::text
);
