-- Make cloudcoresolutions' absolute media links site-relative in mojave's
-- copied database:
--     https://cloudcoresolutions.tail57db3f.ts.net:10000/torus-media/...
--  -> /torus-media/...
-- which mojave's proxy serves from the media bucket under any hostname.
-- Run by `import.sh rewrite`. Idempotent: a second run changes nothing.
--
-- Found on 2026-11-15 in revisions.content and .poster_image,
-- section_resources.poster_image, media_items.url and resource_attempts.content;
-- every text and json column is covered, so later tables are too. Ends by
-- failing if any mention of the old host is left.

BEGIN;

DO $$
DECLARE
    old_prefix constant text := 'https://cloudcoresolutions.tail57db3f.ts.net:10000/torus-media/';
    new_prefix constant text := '/torus-media/';
    r record;
    n bigint;
    total bigint := 0;
BEGIN
    FOR r IN
        SELECT table_name, column_name, data_type
        FROM information_schema.columns c
        JOIN information_schema.tables t USING (table_schema, table_name)
        WHERE c.table_schema = 'public' AND t.table_type = 'BASE TABLE'
          AND data_type IN ('text', 'character varying', 'jsonb', 'json')
    LOOP
        EXECUTE format(
            'UPDATE %1$I SET %2$I = replace(%2$I::text, %3$L, %4$L)::%5$s WHERE %2$I::text LIKE %6$L',
            r.table_name, r.column_name, old_prefix, new_prefix,
            CASE r.data_type WHEN 'character varying' THEN 'varchar' ELSE r.data_type END,
            '%' || old_prefix || '%');
        GET DIAGNOSTICS n = ROW_COUNT;
        IF n > 0 THEN
            RAISE NOTICE '%.%: % rows', r.table_name, r.column_name, n;
            total := total + n;
        END IF;
    END LOOP;
    RAISE NOTICE 'media links rewritten in % rows', total;

    FOR r IN
        SELECT table_name, column_name
        FROM information_schema.columns c
        JOIN information_schema.tables t USING (table_schema, table_name)
        WHERE c.table_schema = 'public' AND t.table_type = 'BASE TABLE'
          AND data_type IN ('text', 'character varying', 'jsonb', 'json')
    LOOP
        EXECUTE format('SELECT count(*) FROM %1$I WHERE %2$I::text LIKE %3$L',
                       r.table_name, r.column_name, '%cloudcoresolutions%') INTO n;
        IF n > 0 THEN
            RAISE EXCEPTION '%.% still mentions cloudcoresolutions in % rows', r.table_name, r.column_name, n;
        END IF;
    END LOOP;
END $$;

COMMIT;
