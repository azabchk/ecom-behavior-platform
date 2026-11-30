-- This model calculates conversion rate and cart abandonment rate from the funnel
SELECT
    viewed_users,
    cart_users,
    purchased_users,
    ROUND(100.0 * purchased_users / viewed_users, 2) AS conversion_rate_pct,
    ROUND(100.0 * (cart_users - purchased_users) / cart_users, 2) AS cart_abandonment_pct
FROM {{ ref('funnel') }}
