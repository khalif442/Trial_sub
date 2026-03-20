SELECT
    organization_id,
    activity_name,
    timestamp,
    converted,
    converted_at,
    trial_start,
    trial_end
FROM raw_events
WHERE organization_id IS NOT NULL

raw_events = your CSV table 