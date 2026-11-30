-- This model cleans the raw products table into a standard staging format
SELECT
    product_id,
    product_name,
    category,
    price,
    rating_rate,
    rating_count
FROM {{ source('staging', 'products') }}
