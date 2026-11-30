# E-commerce User Behavior Platform

End-to-end data engineering pipeline that tracks how users behave in an online store: who visits, who adds to cart, who buys, and who abandons the cart.

## The problem

An online store gets 500 visitors a day, but only a fraction buys. The owner wants to know:
- What is the **conversion rate** (visitors -> buyers)?
- What is the **cart abandonment rate**?
- Which products are added to cart but never purchased?

## Results (real pipeline run, 30 Nov 2026)

| Metric | Value |
|---|---|
| Users who viewed products | 500 |
| Users who added to cart | 156 |
| Users who purchased | 29 |
| **Conversion rate** | **5.80%** |
| **Cart abandonment rate** | **81.41%** |
| Total events processed | 1,197 |

## Architecture

```
Fake Store API (products) ----+
                               +-> Bronze (raw JSON) -> Silver (clean Parquet) -> Postgres Warehouse -> dbt -> Dashboard
Synthetic events (generator) -+                                                              ^ Airflow (daily 06:00)
```

## Stack

| Layer | Tool |
|---|---|
| Extract | Python (requests) + Fake Store API |
| Events | Python synthetic generator (view / add_to_cart / purchase) |
| Clean | DuckDB (JSON -> Parquet) |
| Warehouse | PostgreSQL 16 (Docker) |
| Transform | dbt (staging + marts: funnel, funnel_summary) |
| Orchestration | Apache Airflow 2.10.5 (daily DAG) |
| Visualization | Metabase |
| Explore / validate | DBeaver |

## Project structure

```
ecom-behavior-platform/
├── etl/                  # extract_products.py, generate_events.py
├── lake/bronze|silver|gold
├── sql/                  # 01_clean_to_silver.sql, 02_warehouse_setup.sql
├── ecom_dbt/models/      # staging (stg_events, stg_products), marts (funnel, funnel_summary)
├── airflow/dags/          # ecom_behavior_daily.py
└── docker-compose.yml    # (in retail-data-platform) Postgres + Airflow + Metabase
```

## How to run

```bash
# 1. Extract + generate events
python etl/extract_products.py
python etl/generate_events.py

# 2. Clean bronze -> silver
duckdb < sql/01_clean_to_silver.sql

# 3. Load silver -> Postgres warehouse (port 5433)
duckdb -c "ATTACH 'dbname=retail user=retail_user password=retail_pass host=localhost port=5433' AS pg (TYPE postgres); COPY pg.staging.products FROM 'lake/silver/products.parquet'; COPY pg.staging.events FROM 'lake/silver/events.parquet';"

# 4. Build dbt models
cd ecom_dbt && dbt run

# 5. Or run everything with Airflow: DAG ecom_behavior_daily, daily 06:00, http://localhost:8080
```

## Dashboard (Metabase)

Live dashboard built on the warehouse — funnel KPIs, funnel by stage, events by type, and top products abandoned in cart:

![Metabase dashboard](docs/metabase-dashboard.png)

Run Metabase locally from the infra compose file and open http://localhost:3000 (dashboard "E-commerce User Behavior").

## Key queries

```sql
-- Final funnel numbers
SELECT * FROM staging.funnel_summary;

-- Events by type
SELECT event_type, count(*) FROM staging.events GROUP BY 1 ORDER BY 2 DESC;
```

## Author

**Ahmed Azab** — Data Engineering Intern at DATAI SERVICES
- LinkedIn: linkedin.com/in/azabchk
- GitHub: github.com/azabchk
