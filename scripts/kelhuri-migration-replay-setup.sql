\set ON_ERROR_STOP on
CREATE ROLE anon NOLOGIN;
CREATE ROLE authenticated NOLOGIN;
CREATE SCHEMA auth;
CREATE TABLE auth.users (
  id uuid PRIMARY KEY,
  email text,
  email_confirmed_at timestamptz,
  phone_confirmed_at timestamptz
);
CREATE FUNCTION auth.uid() RETURNS uuid LANGUAGE sql STABLE AS $$
  SELECT nullif(current_setting('request.jwt.claim.sub', true), '')::uuid
$$;
CREATE FUNCTION auth.email() RETURNS text LANGUAGE sql STABLE AS $$
  SELECT current_setting('request.jwt.claim.email', true)
$$;
CREATE TABLE public.courses (
  id text PRIMARY KEY,
  title text NOT NULL,
  description text NOT NULL DEFAULT '',
  total_lessons integer NOT NULL DEFAULT 0
);
CREATE TABLE public.enrollments (
  user_id uuid NOT NULL,
  course_id text NOT NULL REFERENCES public.courses(id),
  status text NOT NULL DEFAULT 'active',
  completed_at timestamptz,
  PRIMARY KEY (user_id, course_id)
);
CREATE TABLE public.lesson_progress (
  user_id uuid NOT NULL,
  course_id text NOT NULL REFERENCES public.courses(id),
  lesson_key text NOT NULL,
  completed_at timestamptz NOT NULL DEFAULT now(),
  PRIMARY KEY (user_id, course_id, lesson_key)
);
CREATE FUNCTION public.is_site_owner() RETURNS boolean
LANGUAGE sql STABLE AS $$ SELECT false $$;
CREATE FUNCTION public.has_completed_lesson_prefix(
  p_completed_keys text[], p_lesson_order text[], p_target_index integer
) RETURNS boolean LANGUAGE sql IMMUTABLE AS $$
  SELECT COALESCE(
    (SELECT bool_and(p_lesson_order[i] = ANY(COALESCE(p_completed_keys, ARRAY[]::text[])))
     FROM generate_series(1, p_target_index - 1) AS g(i)),
    true
  )
$$;
GRANT USAGE ON SCHEMA public, auth TO authenticated;
GRANT EXECUTE ON ALL FUNCTIONS IN SCHEMA auth TO authenticated;
