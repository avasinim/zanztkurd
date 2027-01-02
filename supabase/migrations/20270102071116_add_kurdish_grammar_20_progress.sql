-- Register the Persian-language Kurdish grammar course independently from Kelhuri.
-- This migration changes only the course row and the private completion helper.
INSERT INTO public.courses (id, title, description, total_lessons)
VALUES (
  'kurdish-grammar-20',
  'دستور زبان کوردی',
  'کۆرسی ئەکادێمیی دستور و ڕێزمانی کوردی ناوەندی/سۆرانی، لە ٢٠ وانەدا.',
  20
)
ON CONFLICT (id) DO NOTHING;

DO $course_guard$
BEGIN
  IF NOT EXISTS (
    SELECT 1 FROM public.courses
    WHERE id = 'kurdish-grammar-20'
      AND total_lessons = 20
      AND title = 'دستور زبان کوردی'
  ) THEN
    RAISE EXCEPTION 'KURDISH_GRAMMAR_COURSE_SEED_MISMATCH';
  END IF;
END
$course_guard$;

DO $migration$
DECLARE
  target_schema text;
  target_function text;
  function_body text := $body$
DECLARE
  uid uuid := auth.uid();
  total_count integer;
  completed_count integer := 0;
  new_status text := 'active';
  lesson_order text[];
  lesson_index integer;
  completed_keys text[];
BEGIN
  IF uid IS NULL THEN RAISE EXCEPTION 'AUTH_REQUIRED'; END IF;

  IF NOT public.is_site_owner() AND NOT EXISTS (
    SELECT 1 FROM auth.users u
    WHERE u.id = uid AND (u.email_confirmed_at IS NOT NULL OR u.phone_confirmed_at IS NOT NULL)
  ) THEN RAISE EXCEPTION 'EMAIL_NOT_VERIFIED'; END IF;

  IF p_course_id = 'phonetics-phonology-kurdik' THEN
    SELECT array_agg('course-2-' || lpad(n::text,2,'0') || '.html' ORDER BY n)
      INTO lesson_order FROM generate_series(1,32) AS g(n);
  ELSIF p_course_id = 'kurmanji-dengnasi-27' THEN
    SELECT array_agg('kurmanji-dengnasi-lesson-' || lpad(n::text,2,'0') || '.html' ORDER BY n)
      INTO lesson_order FROM generate_series(1,27) AS g(n);
  ELSIF p_course_id = 'kurmanji-course-1' THEN
    SELECT array_agg('kurmanji-course-1-lesson-' || lpad(n::text,2,'0') || '.html' ORDER BY n)
      INTO lesson_order FROM generate_series(1,26) AS g(n);
  ELSIF p_course_id = 'kurmanji-course-2' THEN
    SELECT array_agg('kurmanji-course-2-lesson-' || lpad(n::text,2,'0') || '.html' ORDER BY n)
      INTO lesson_order FROM generate_series(1,12) AS g(n);
  ELSIF p_course_id IN ('kelhuri-grammar-20', 'kurdish-grammar-20') THEN
    SELECT array_agg('lesson-' || lpad(n::text,2,'0') || '.html' ORDER BY n)
      INTO lesson_order FROM generate_series(1,20) AS g(n);
  ELSIF p_course_id = 'kelhuri-orthography-12' THEN
    SELECT array_agg('kelhuri-orthography-lesson-' || lpad(n::text,2,'0') || '.html' ORDER BY n)
      INTO lesson_order FROM generate_series(1,12) AS g(n);
  ELSIF p_course_id = 'orthography-kurdik' THEN
    lesson_order := ARRAY[
      '017.html','018.html','019.html','020.html','021.html','022.html','023.html','024.html',
      '025.html','026.html','027.html','028.html','029.html','030.html','031.html','032.html',
      '033.html','034.html','035.html','036.html','037.html','038.html','039.html','040.html',
      '041.html','042.html','043.html','044.html','046.html','047.html','048.html','049.html',
      '050.html','051.html','045.html','052.html','053.html','054.html','055.html','056.html',
      '057.html','058.html'
    ];
  ELSE
    RAISE EXCEPTION 'COURSE_NOT_FOUND';
  END IF;

  lesson_index := array_position(lesson_order, p_lesson_key);
  IF lesson_index IS NULL THEN RAISE EXCEPTION 'INVALID_LESSON'; END IF;

  IF NOT EXISTS (
    SELECT 1 FROM public.enrollments e
    WHERE e.user_id = uid AND e.course_id = p_course_id AND e.status IN ('active','completed')
  ) AND NOT public.is_site_owner() THEN
    RAISE EXCEPTION 'NOT_ENROLLED';
  END IF;

  IF lesson_index > 1 AND (p_course_id = 'orthography-kurdik' OR NOT public.is_site_owner()) THEN
    SELECT COALESCE(array_agg(lp.lesson_key), ARRAY[]::text[])
      INTO completed_keys
    FROM public.lesson_progress lp
    WHERE lp.user_id = uid AND lp.course_id = p_course_id;

    IF NOT public.has_completed_lesson_prefix(completed_keys, lesson_order, lesson_index) THEN
      RAISE EXCEPTION 'PREVIOUS_LESSON_REQUIRED';
    END IF;
  END IF;

  INSERT INTO public.lesson_progress(user_id, course_id, lesson_key, completed_at)
  VALUES (uid, p_course_id, p_lesson_key, now())
  ON CONFLICT (user_id, course_id, lesson_key)
  DO UPDATE SET completed_at = EXCLUDED.completed_at;

  SELECT c.total_lessons INTO total_count FROM public.courses c WHERE c.id = p_course_id;

  IF p_course_id IN (
    'phonetics-phonology-kurdik','kurmanji-course-1','kurmanji-course-2',
    'kurmanji-dengnasi-27','kelhuri-grammar-20','kelhuri-orthography-12',
    'kurdish-grammar-20'
  ) THEN
    SELECT count(*) INTO completed_count
    FROM public.lesson_progress lp
    WHERE lp.user_id = uid AND lp.course_id = p_course_id
      AND lp.lesson_key = ANY(lesson_order);
  ELSE
    SELECT count(*) INTO completed_count
    FROM public.lesson_progress lp
    WHERE lp.user_id = uid AND lp.course_id = p_course_id
      AND lp.lesson_key = ANY(ARRAY[
        '017.html','018.html','019.html','020.html','021.html','022.html','023.html',
        '024.html','025.html','026.html','027.html','028.html','029.html','030.html',
        '031.html','032.html','033.html','034.html','035.html','036.html','037.html'
      ]);

    IF (SELECT count(*) FROM public.lesson_progress lp WHERE lp.user_id=uid AND lp.course_id=p_course_id
      AND lp.lesson_key=ANY(ARRAY['038.html','039.html','040.html','041.html','042.html','043.html','044.html']))=7
      THEN completed_count := completed_count + 1; END IF;
    IF (SELECT count(*) FROM public.lesson_progress lp WHERE lp.user_id=uid AND lp.course_id=p_course_id
      AND lp.lesson_key=ANY(ARRAY['046.html','047.html','048.html','049.html','050.html','051.html']))=6
      THEN completed_count := completed_count + 1; END IF;
    IF EXISTS(SELECT 1 FROM public.lesson_progress lp WHERE lp.user_id=uid AND lp.course_id=p_course_id AND lp.lesson_key='045.html')
      THEN completed_count := completed_count + 1; END IF;
    IF (SELECT count(*) FROM public.lesson_progress lp WHERE lp.user_id=uid AND lp.course_id=p_course_id
      AND lp.lesson_key=ANY(ARRAY['052.html','053.html','054.html','055.html','056.html','057.html']))=6
      THEN completed_count := completed_count + 1; END IF;
    IF EXISTS(SELECT 1 FROM public.lesson_progress lp WHERE lp.user_id=uid AND lp.course_id=p_course_id AND lp.lesson_key='058.html')
      THEN completed_count := completed_count + 1; END IF;
  END IF;

  IF completed_count >= total_count THEN
    new_status := 'completed';
    UPDATE public.enrollments SET status='completed', completed_at=COALESCE(completed_at, now())
    WHERE user_id=uid AND course_id=p_course_id;
  END IF;

  RETURN jsonb_build_object('status', new_status, 'completed_count', completed_count,
    'total_lessons', total_count, 'course_completed', (new_status='completed'));
END;
$body$;
BEGIN
  -- Test uses a private SECURITY DEFINER helper behind a public INVOKER wrapper.
  -- Production currently exposes public.complete_lesson as SECURITY DEFINER.
  -- Preserve either architecture; never convert the public wrapper's security mode.
  IF to_regprocedure('private.complete_lesson_impl(text,text)') IS NOT NULL THEN
    target_schema := 'private';
    target_function := 'complete_lesson_impl';
  ELSIF to_regprocedure('public.complete_lesson(text,text)') IS NOT NULL THEN
    target_schema := 'public';
    target_function := 'complete_lesson';
  ELSE
    RAISE EXCEPTION 'COMPLETE_LESSON_FUNCTION_NOT_FOUND';
  END IF;

  EXECUTE format(
    'CREATE OR REPLACE FUNCTION %I.%I(p_course_id text, p_lesson_key text) RETURNS jsonb LANGUAGE plpgsql SECURITY DEFINER SET search_path TO %L AS $function$%s$function$',
    target_schema,
    target_function,
    '',
    function_body
  );

  IF target_schema = 'private' THEN
    REVOKE ALL ON FUNCTION private.complete_lesson_impl(text,text) FROM PUBLIC, anon;
    GRANT EXECUTE ON FUNCTION private.complete_lesson_impl(text,text) TO authenticated, service_role;
  END IF;
END
$migration$;

REVOKE ALL ON FUNCTION private.complete_lesson_impl(text,text) FROM PUBLIC, anon;
GRANT EXECUTE ON FUNCTION private.complete_lesson_impl(text,text) TO authenticated, service_role;
