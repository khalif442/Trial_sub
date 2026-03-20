WITH trial_goals AS (
    SELECT * FROM trial_goals
),

activation AS (
    SELECT
        organization_id,

        viewed_schedule,
        created_shift,
        used_punch_clock,
        approved_shift,
        communicated,

        CASE
            WHEN viewed_schedule = 1
             AND created_shift = 1
             AND used_punch_clock = 1
             AND approved_shift = 1
            THEN 1 ELSE 0
        END AS is_activated

    FROM trial
)

SELECT * FROM activation;

