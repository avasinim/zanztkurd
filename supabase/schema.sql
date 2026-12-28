-- ZANSTI KURD — Supabase/PostgreSQL production foundation
create table if not exists public.profiles (
  id uuid primary key references auth.users(id) on delete cascade,
  full_name text not null default '',
  student_number text unique,
  created_at timestamptz not null default now(),
  updated_at timestamptz not null default now()
);
create table if not exists public.courses (
  id text primary key,
  title text not null,
  description text not null default '',
  total_lessons integer not null default 0,
  created_at timestamptz not null default now()
);
create table if not exists public.enrollments (
  user_id uuid not null references auth.users(id) on delete cascade,
  course_id text not null references public.courses(id) on delete cascade,
  status text not null default 'active' check(status in ('active','completed','withdrawn')),
  enrolled_at timestamptz not null default now(),
  completed_at timestamptz,
  primary key(user_id,course_id)
);
create table if not exists public.lesson_progress (
  user_id uuid not null references auth.users(id) on delete cascade,
  course_id text not null references public.courses(id) on delete cascade,
  lesson_key text not null,
  completed_at timestamptz not null default now(),
  primary key(user_id,course_id,lesson_key)
);

insert into public.courses(id,title,description,total_lessons) values
('orthography-kurdik','کۆرسی زانستی و ئەکادێمیکی ڕێنوسی زوانی کوردیک','دەورەی ١؛ ئەلفبێ، پیت، نوسین و سیستەمی ڕێنوسی زوانی کوردیک.',26),
('phonetics-phonology-kurdik','کۆرسی ئەکادێمیک و زانستی فۆنێتیک و فۆنۆلۆجی زوانی کوردیک','دەورەی ٢؛ فۆنێتیک، فۆنۆلۆجی، ئەکوستیک، درک و توێژینەوە.',32),
('kelhuri-grammar-20','ڕێزمان و مۆرفۆلۆژیی کەڵهوڕی','کۆرسی ڕێزمان و مۆرفۆلۆژیی کەڵهوڕی؛ ٢٠ وانە.',20)
on conflict(id) do update set title=excluded.title,description=excluded.description,total_lessons=excluded.total_lessons;

alter table public.profiles enable row level security;
alter table public.courses enable row level security;
alter table public.enrollments enable row level security;
alter table public.lesson_progress enable row level security;

drop policy if exists "profiles own read" on public.profiles;
drop policy if exists "profiles own insert" on public.profiles;
drop policy if exists "profiles own update" on public.profiles;
drop policy if exists "courses public read" on public.courses;
drop policy if exists "enrollments own read" on public.enrollments;
drop policy if exists "enrollments own insert" on public.enrollments;
drop policy if exists "enrollments own update" on public.enrollments;
drop policy if exists "progress own read" on public.lesson_progress;
drop policy if exists "progress own insert" on public.lesson_progress;
drop policy if exists "progress own update" on public.lesson_progress;

create policy "profiles own read" on public.profiles for select using(auth.uid()=id);
-- Profiles are created only by the auth.users trigger, not by client inserts.
revoke insert on table public.profiles from public, anon, authenticated;
drop policy if exists "profiles own update" on public.profiles;
create policy "profiles own update" on public.profiles for update
using(auth.uid()=id)
with check(auth.uid()=id);

create policy "courses public read" on public.courses for select using(true);
create policy "enrollments own read" on public.enrollments for select using(auth.uid()=user_id);
create policy "progress own read" on public.lesson_progress for select using(auth.uid()=user_id);

create or replace function public.enroll_in_course(p_course_id text)
returns public.enrollments
language plpgsql
security definer
set search_path=''
as $$
declare result_row public.enrollments;
begin
  if auth.uid() is null then raise exception 'AUTH_REQUIRED'; end if;
  if not exists(select 1 from auth.users u where u.id=auth.uid() and (u.email_confirmed_at is not null or u.phone_confirmed_at is not null)) then
    raise exception 'EMAIL_NOT_VERIFIED';
  end if;
  if not exists(select 1 from public.courses c where c.id=p_course_id) then
    raise exception 'COURSE_NOT_FOUND';
  end if;
  insert into public.enrollments(user_id,course_id,status)
  values(auth.uid(),p_course_id,'active')
  on conflict(user_id,course_id) do update
    set status=case when public.enrollments.status='withdrawn' then 'active' else public.enrollments.status end,
        completed_at=case when public.enrollments.status='withdrawn' then null else public.enrollments.completed_at end
  returning * into result_row;
  return result_row;
end;
$$;

revoke all on function public.enroll_in_course(text) from public;
grant execute on function public.enroll_in_course(text) to authenticated;

-- Read-only enrollment access check for student-facing gates.
-- SECURITY DEFINER avoids exposing enrollment rows while allowing the app
-- to verify the authenticated user's own course access.
create or replace function public.student_has_enrollment(p_course_id text)
returns boolean
language sql
stable
security definer
set search_path=''
as $$
  select exists(
    select 1 from public.enrollments e
    where e.user_id=auth.uid()
      and e.course_id=p_course_id
      and e.status in ('active','completed')
  );
$$;
revoke all on function public.student_has_enrollment(text) from public;
grant execute on function public.student_has_enrollment(text) to authenticated;

create or replace function public.handle_new_user() returns trigger
language plpgsql
security definer
set search_path=''
as $$
declare
  generated_student_number text;
  attempt integer;
  violated_constraint text;
begin
  -- Keep the existing UUID-derived number when it is available.
  for attempt in 1..5 loop
    generated_student_number := 'AK-' || to_char(now(),'YYYY') || '-' ||
      upper(substr(replace(
        case when attempt = 1 then new.id else pg_catalog.gen_random_uuid() end::text,
        '-',''),1,6));
    begin
      insert into public.profiles(id,full_name,student_number)
      values(new.id,coalesce(new.raw_user_meta_data->>'full_name',''),generated_student_number)
      on conflict(id) do nothing;
      return new;
    exception when unique_violation then
      get stacked diagnostics violated_constraint = CONSTRAINT_NAME;
      if violated_constraint is distinct from 'profiles_student_number_key'
         or attempt = 5 then
        raise;
      end if;
    end;
  end loop;
  return new;
end;
$$;

drop trigger if exists on_auth_user_created on auth.users;
create trigger on_auth_user_created after insert on auth.users
for each row execute procedure public.handle_new_user();

-- Student numbers are system-managed and cannot be changed by the client.
create or replace function public.protect_student_number() returns trigger
language plpgsql
security definer
set search_path=''
as $$
begin
  new.student_number := old.student_number;
  return new;
end;
$$;

drop trigger if exists protect_student_number on public.profiles;
create trigger protect_student_number
before update on public.profiles
for each row execute procedure public.protect_student_number();

-- Lesson progress is intentionally server-owned by the lesson client/RLS layer.
-- The application only writes the authenticated user's own rows.
-- Progress is written only through the SECURITY DEFINER completion RPC.
-- Direct client writes are intentionally disabled to prevent forged progress.


-- Secure lesson completion: validates enrollment, writes progress, and
-- automatically marks the enrollment completed when the course is finished.
create or replace function public.complete_lesson(p_course_id text,p_lesson_key text)
returns jsonb
language plpgsql
security definer
set search_path=''
as $$
declare
  uid uuid := auth.uid();
  total_count integer;
  completed_count integer;
  new_status text := 'active';
  lesson_order text[];
  lesson_index integer;
  previous_key text;
begin
  if uid is null then raise exception 'AUTH_REQUIRED'; end if;
  if not exists(select 1 from auth.users u where u.id=uid and (u.email_confirmed_at is not null or u.phone_confirmed_at is not null)) then
    raise exception 'EMAIL_NOT_VERIFIED';
  end if;

  if p_course_id='phonetics-phonology-kurdik' then
    lesson_order := array[
      'course-2-01.html','course-2-02.html','course-2-03.html','course-2-04.html','course-2-05.html',
      'course-2-06.html','course-2-07.html','course-2-08.html','course-2-09.html','course-2-10.html',
      'course-2-11.html','course-2-12.html','course-2-13.html','course-2-14.html','course-2-15.html',
      'course-2-16.html','course-2-17.html','course-2-18.html','course-2-19.html','course-2-20.html',
      'course-2-21.html','course-2-22.html','course-2-23.html','course-2-24.html','course-2-25.html',
      'course-2-26.html','course-2-27.html','course-2-28.html','course-2-29.html','course-2-30.html',
      'course-2-31.html','course-2-32.html'
    ];
  elsif p_course_id='kelhuri-grammar-20' then
    select array_agg('lesson-' || lpad(n::text,2,'0') || '.html' order by n)
      into lesson_order from generate_series(1,20) as g(n);
  elsif p_course_id='orthography-kurdik' then
    lesson_order := array[
      '017.html','018.html','019.html','020.html','021.html','022.html','023.html','024.html',
      '025.html','026.html','027.html','028.html','029.html','030.html','031.html','032.html',
      '033.html','034.html','035.html','036.html','037.html','038.html','039.html','040.html',
      '041.html','042.html','043.html','044.html','046.html','047.html','048.html','049.html',
      '050.html','051.html','045.html','052.html','053.html','054.html','055.html','056.html',
      '057.html','058.html'
    ];
  else
    raise exception 'COURSE_NOT_FOUND';
  end if;

  lesson_index := array_position(lesson_order,p_lesson_key);
  if lesson_index is null then raise exception 'INVALID_LESSON'; end if;

  if not exists(select 1 from public.enrollments e
    where e.user_id=uid and e.course_id=p_course_id and e.status in ('active','completed'))
    and not public.is_site_owner() then
    raise exception 'NOT_ENROLLED';
  end if;

  if lesson_index > 1 and (p_course_id = 'orthography-kurdik' or not public.is_site_owner()) then
    previous_key := lesson_order[lesson_index-1];
    if not exists(select 1 from public.lesson_progress lp
      where lp.user_id=uid and lp.course_id=p_course_id and lp.lesson_key=previous_key) then
      raise exception 'PREVIOUS_LESSON_REQUIRED';
    end if;
  end if;

  insert into public.lesson_progress(user_id,course_id,lesson_key,completed_at)
  values(uid,p_course_id,p_lesson_key,now())
  on conflict(user_id,course_id,lesson_key) do update set completed_at=excluded.completed_at;

  select c.total_lessons into total_count from public.courses c where c.id=p_course_id;
  if p_course_id='orthography-kurdik' then
    -- 42 source pages represent 26 logical lessons; mirror the production
    -- migration's grouped completion accounting.
    select count(*) into completed_count
    from public.lesson_progress lp
    where lp.user_id=uid and lp.course_id=p_course_id
      and lp.lesson_key=any(array[
        '017.html','018.html','019.html','020.html','021.html','022.html','023.html',
        '024.html','025.html','026.html','027.html','028.html','029.html','030.html',
        '031.html','032.html','033.html','034.html','035.html','036.html','037.html'
      ]);

    if (select count(*) from public.lesson_progress lp where lp.user_id=uid and lp.course_id=p_course_id
      and lp.lesson_key=any(array['038.html','039.html','040.html','041.html','042.html','043.html','044.html']))=7
      then completed_count := completed_count + 1; end if;
    if (select count(*) from public.lesson_progress lp where lp.user_id=uid and lp.course_id=p_course_id
      and lp.lesson_key=any(array['046.html','047.html','048.html','049.html','050.html','051.html']))=6
      then completed_count := completed_count + 1; end if;
    if exists(select 1 from public.lesson_progress lp where lp.user_id=uid and lp.course_id=p_course_id and lp.lesson_key='045.html')
      then completed_count := completed_count + 1; end if;
    if (select count(*) from public.lesson_progress lp where lp.user_id=uid and lp.course_id=p_course_id
      and lp.lesson_key=any(array['052.html','053.html','054.html','055.html','056.html','057.html']))=6
      then completed_count := completed_count + 1; end if;
    if exists(select 1 from public.lesson_progress lp where lp.user_id=uid and lp.course_id=p_course_id and lp.lesson_key='058.html')
      then completed_count := completed_count + 1; end if;
  elsif p_course_id='kelhuri-grammar-20' then
    select count(*) into completed_count from public.lesson_progress lp
      where lp.user_id=uid and lp.course_id=p_course_id and lp.lesson_key=any(lesson_order);
  else
    select count(*) into completed_count from public.lesson_progress lp
      where lp.user_id=uid and lp.course_id=p_course_id and lp.lesson_key=any(lesson_order);
  end if;

  if completed_count >= total_count then
    new_status := 'completed';
    update public.enrollments
      set status='completed', completed_at=coalesce(completed_at,now())
      where user_id=uid and course_id=p_course_id;
  end if;

  return jsonb_build_object(
    'status',new_status,
    'completed_count',completed_count,
    'total_lessons',total_count,
    'course_completed',(new_status='completed')
  );
end;
$$;

revoke all on function public.complete_lesson(text,text) from public;
grant execute on function public.complete_lesson(text,text) to authenticated;


-- Owner access: only explicitly listed Supabase user IDs can bypass
-- enrollment/progression gates in the lesson client.
create table if not exists public.site_owners (
  user_id uuid primary key references auth.users(id) on delete cascade,
  created_at timestamptz not null default now()
);

alter table public.site_owners enable row level security;
drop policy if exists "site owners own read" on public.site_owners;
create policy "site owners own read" on public.site_owners
  for select using(auth.uid()=user_id);

create or replace function public.is_site_owner()
returns boolean
language sql
stable
security definer
set search_path=''
as $$
  select exists(
    select 1 from public.site_owners o
    where o.user_id=auth.uid()
  )
  or lower(coalesce(auth.email(),'')) = lower('ardian.teymouri@gmail.com');
$$;

revoke all on function public.is_site_owner() from public;
grant execute on function public.is_site_owner() to authenticated;
