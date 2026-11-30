-- This model builds the user funnel: how many users reached each step
SELECT
    count(DISTINCT CASE WHEN event_type = 'view' THEN user_id END) AS viewed_users,
    count(DISTINCT CASE WHEN event_type = 'add_to_cart' THEN user_id END) AS cart_users,
    count(DISTINCT CASE WHEN event_type = 'purchase' THEN user_id END) AS purchased_users
FROM {{ ref('stg_events') }}
