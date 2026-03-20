WITH base AS (
    SELECT
        organization_id,
        activity_name
    FROM vip_events
),

aggregated AS (
    SELECT
        organization_id,

        MAX(CASE WHEN activity_name = 'Mobile.Schedule.Loaded' THEN 1 ELSE 0 END) AS viewed_schedule,
        MAX(CASE WHEN activity_name = 'Scheduling.Shift.Created' THEN 1 ELSE 0 END) AS created_shift,
        MAX(CASE WHEN activity_name = 'PunchClock.PunchedIn' THEN 1 ELSE 0 END) AS used_punch_clock,
        MAX(CASE WHEN activity_name = 'Scheduling.Shift.Approved' THEN 1 ELSE 0 END) AS approved_shift,
        MAX(CASE WHEN activity_name = 'Communication.Message.Created' THEN 1 ELSE 0 END) AS communicated
    
    FROM base
    GROUP BY organization_id
)

SELECT * FROM aggregated;