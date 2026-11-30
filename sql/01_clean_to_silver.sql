-- This script cleans the bronze JSON files and writes clean Parquet files to the silver layer
-- Run: duckdb < sql/01_clean_to_silver.sql

-- Step 1: Clean products - split rating into two columns, trim category
CREATE OR REPLACE TABLE products_clean AS
SELECT
    id AS product_id,
    TRIM(title) AS product_name,
    TRIM(category) AS category,
    CAST(price AS DECIMAL(10, 2)) AS price,
    rating.rate AS rating_rate,
    rating.count AS rating_count
FROM read_json('lake/bronze/products.json');

-- Step 2: Clean events - convert event_time to timestamp, add event_date
CREATE OR REPLACE TABLE events_clean AS
SELECT
    user_id,
    event_type,
    product_id,
    CAST(event_time AS TIMESTAMP) AS event_time,
    CAST(event_time AS DATE) AS event_date
FROM read_json('lake/bronze/events.json');

-- Step 3: Write clean tables to the silver layer as Parquet
COPY products_clean TO 'lake/silver/products.parquet' (FORMAT PARQUET);
COPY events_clean TO 'lake/silver/events.parquet' (FORMAT PARQUET);

-- Step 4: Verify - row counts must match the bronze files
SELECT 'products' AS table_name, count(*) AS rows FROM products_clean
UNION ALL
SELECT 'events', count(*) FROM events_clean;