-- This model cleans the raw events table into a standard staging format
SELECT
    user_id,
    event_type,
    product_id,
    event_time,
    event_date
FROM {{ source('staging', 'events') }}
