\set ON_ERROR_STOP on
INSERT INTO auth.users(id,email,email_confirmed_at) VALUES
 ('11111111-1111-4111-8111-111111111111','learner1@example.test',now()),
 ('22222222-2222-4222-8222-222222222222','learner2@example.test',now()),
 ('33333333-3333-4333-8333-333333333333','unverified@example.test',NULL);
INSERT INTO public.enrollments(user_id,course_id,status) VALUES
 ('11111111-1111-4111-8111-111111111111','kurdish-grammar-20','active'),
 ('22222222-2222-4222-8222-222222222222','kelhuri-grammar-20','active');

DO $checks$
BEGIN
  IF (SELECT count(*) FROM public.courses WHERE id='kurdish-grammar-20' AND total_lessons=20) <> 1 THEN
    RAISE EXCEPTION 'KURDISH_GRAMMAR_COURSE_SEED_MISSING';
  END IF;
  IF (SELECT prosecdef FROM pg_proc WHERE oid='public.complete_lesson(text,text)'::regprocedure) IS DISTINCT FROM true THEN
    RAISE EXCEPTION 'PRODUCTION_PUBLIC_RPC_MUST_REMAIN_SECURITY_DEFINER';
  END IF;
  IF NOT (SELECT proconfig @> ARRAY['search_path=""'] FROM pg_proc WHERE oid='public.complete_lesson(text,text)'::regprocedure) THEN
    RAISE EXCEPTION 'PRODUCTION_PUBLIC_RPC_SEARCH_PATH_NOT_EMPTY';
  END IF;
  IF to_regprocedure('private.complete_lesson_impl(text,text)') IS NOT NULL THEN
    RAISE EXCEPTION 'PRODUCTION_ARCHITECTURE_MUST_NOT_REQUIRE_PRIVATE_HELPER';
  END IF;
  IF has_function_privilege('anon','public.complete_lesson(text,text)','EXECUTE') THEN
    RAISE EXCEPTION 'ANON_MUST_NOT_EXECUTE_PUBLIC_RPC';
  END IF;
  IF NOT has_function_privilege('authenticated','public.complete_lesson(text,text)','EXECUTE') THEN
    RAISE EXCEPTION 'AUTHENTICATED_PUBLIC_RPC_GRANT_MISSING';
  END IF;
END
$checks$;

SET ROLE authenticated;
SELECT set_config('request.jwt.claim.sub','11111111-1111-4111-8111-111111111111',false);
DO $learner1$
DECLARE result jsonb; n integer;
BEGIN
  BEGIN
    PERFORM public.complete_lesson('kurdish-grammar-20','lesson-02.html');
    RAISE EXCEPTION 'SEQUENCE_GUARD_DID_NOT_FIRE';
  EXCEPTION WHEN OTHERS THEN
    IF SQLERRM <> 'PREVIOUS_LESSON_REQUIRED' THEN RAISE; END IF;
  END;
  BEGIN
    PERFORM public.complete_lesson('kurdish-grammar-20','lesson-21.html');
    RAISE EXCEPTION 'INVALID_LESSON_GUARD_DID_NOT_FIRE';
  EXCEPTION WHEN OTHERS THEN
    IF SQLERRM <> 'INVALID_LESSON' THEN RAISE; END IF;
  END;
  FOR n IN 1..20 LOOP
    result := public.complete_lesson('kurdish-grammar-20',
      'lesson-' || lpad(n::text,2,'0') || '.html');
  END LOOP;
  IF (result->>'completed_count')::integer <> 20
     OR result->>'status' <> 'completed'
     OR result->>'course_completed' <> 'true' THEN
    RAISE EXCEPTION 'KURDISH_GRAMMAR_COMPLETION_RESULT_MISMATCH: %', result;
  END IF;
  IF (SELECT status FROM public.enrollments
      WHERE user_id=auth.uid() AND course_id='kurdish-grammar-20') <> 'completed' THEN
    RAISE EXCEPTION 'KURDISH_GRAMMAR_ENROLLMENT_NOT_COMPLETED';
  END IF;
  IF (SELECT count(*) FROM public.lesson_progress
      WHERE user_id=auth.uid() AND course_id='kurdish-grammar-20') <> 20 THEN
    RAISE EXCEPTION 'KURDISH_GRAMMAR_PROGRESS_ROW_COUNT_MISMATCH';
  END IF;
END
$learner1$;

SELECT set_config('request.jwt.claim.sub','22222222-2222-4222-8222-222222222222',false);
DO $not_enrolled$
BEGIN
  BEGIN
    PERFORM public.complete_lesson('kurdish-grammar-20','lesson-01.html');
    RAISE EXCEPTION 'NON_ENROLLED_LEARNER_WAS_ALLOWED';
  EXCEPTION WHEN OTHERS THEN
    IF SQLERRM <> 'NOT_ENROLLED' THEN RAISE; END IF;
  END;
END
$not_enrolled$;

SELECT set_config('request.jwt.claim.sub','33333333-3333-4333-8333-333333333333',false);
DO $unverified$
BEGIN
  BEGIN
    PERFORM public.complete_lesson('kurdish-grammar-20','lesson-01.html');
    RAISE EXCEPTION 'UNVERIFIED_LEARNER_WAS_ALLOWED';
  EXCEPTION WHEN OTHERS THEN
    IF SQLERRM <> 'EMAIL_NOT_VERIFIED' THEN RAISE; END IF;
  END;
END
$unverified$;

SELECT set_config('request.jwt.claim.sub','22222222-2222-4222-8222-222222222222',false);
DO $learner2$
DECLARE result jsonb;
BEGIN
  result := public.complete_lesson('kelhuri-grammar-20','lesson-01.html');
  IF (result->>'completed_count')::integer <> 1 OR result->>'status' <> 'active' THEN
    RAISE EXCEPTION 'EXISTING_KELHURI_COURSE_REGRESSION: %', result;
  END IF;
END
$learner2$;
RESET ROLE;
SELECT 'KURDISH_GRAMMAR_PRODUCTION_ARCHITECTURE_REPLAY_OK' AS result;
