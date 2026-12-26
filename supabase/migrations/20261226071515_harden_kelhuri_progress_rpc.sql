-- Harden the Kelhuri progress RPC surface in the isolated test project.
-- Keep the existing completion implementation private; expose only an invoker wrapper.
BEGIN;

CREATE SCHEMA IF NOT EXISTS private;
REVOKE ALL ON SCHEMA private FROM PUBLIC, anon;
GRANT USAGE ON SCHEMA private TO authenticated;

ALTER FUNCTION public.complete_lesson(text,text) SET SCHEMA private;
ALTER FUNCTION private.complete_lesson(text,text) RENAME TO complete_lesson_impl;

REVOKE ALL ON FUNCTION private.complete_lesson_impl(text,text) FROM PUBLIC, anon;
GRANT EXECUTE ON FUNCTION private.complete_lesson_impl(text,text) TO authenticated;

CREATE OR REPLACE FUNCTION public.complete_lesson(p_course_id text,p_lesson_key text)
RETURNS jsonb
LANGUAGE sql
SECURITY INVOKER
SET search_path TO ''
AS $function$
  SELECT private.complete_lesson_impl(p_course_id,p_lesson_key);
$function$;

REVOKE ALL ON FUNCTION public.complete_lesson(text,text) FROM PUBLIC, anon;
GRANT EXECUTE ON FUNCTION public.complete_lesson(text,text) TO authenticated;

ALTER FUNCTION public.can_read_lesson_content(text,text) SECURITY INVOKER;

COMMIT;
