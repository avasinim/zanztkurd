\set ON_ERROR_STOP on
INSERT INTO auth.users(id,email,email_confirmed_at)
VALUES ('11111111-1111-4111-8111-111111111111','learner@example.test',now());
INSERT INTO public.enrollments(user_id,course_id,status)
VALUES ('11111111-1111-4111-8111-111111111111','kelhuri-grammar-20','active');
SELECT set_config('request.jwt.claim.sub','11111111-1111-4111-8111-111111111111',false);
DO $$
DECLARE result jsonb;
BEGIN
  IF (SELECT total_lessons FROM public.courses WHERE id='kelhuri-grammar-20') <> 20 THEN
    RAISE EXCEPTION 'COURSE_SEED_MISMATCH';
  END IF;
  IF has_function_privilege('anon','public.complete_lesson(text,text)','EXECUTE') THEN
    RAISE EXCEPTION 'ANON_EXECUTE_SHOULD_BE_REVOKED';
  END IF;
  IF NOT has_function_privilege('authenticated','public.complete_lesson(text,text)','EXECUTE') THEN
    RAISE EXCEPTION 'AUTHENTICATED_EXECUTE_MISSING';
  END IF;
  BEGIN
    PERFORM public.complete_lesson('kelhuri-grammar-20','lesson-02.html');
    RAISE EXCEPTION 'SEQUENCE_GUARD_DID_NOT_FIRE';
  EXCEPTION WHEN OTHERS THEN
    IF SQLERRM <> 'PREVIOUS_LESSON_REQUIRED' THEN RAISE; END IF;
  END;
  FOR n IN 1..20 LOOP
    result := public.complete_lesson(
      'kelhuri-grammar-20',
      'lesson-' || lpad(n::text,2,'0') || '.html'
    );
  END LOOP;
  IF (result->>'completed_count')::integer <> 20
     OR result->>'status' <> 'completed'
     OR result->>'course_completed' <> 'true' THEN
    RAISE EXCEPTION 'COURSE_COMPLETION_RESULT_MISMATCH: %', result;
  END IF;
  IF (SELECT status FROM public.enrollments
      WHERE user_id=auth.uid() AND course_id='kelhuri-grammar-20') <> 'completed' THEN
    RAISE EXCEPTION 'ENROLLMENT_NOT_MARKED_COMPLETED';
  END IF;
  IF (SELECT count(*) FROM public.lesson_progress
      WHERE user_id=auth.uid() AND course_id='kelhuri-grammar-20') <> 20 THEN
    RAISE EXCEPTION 'PROGRESS_ROW_COUNT_MISMATCH';
  END IF;
END $$;
SELECT 'KELHURI_MIGRATION_REPLAY_OK' AS result;
