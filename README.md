# dbt Data Warehouse — Star Schema Design & Transformation

Production-grade data warehouse built with dbt-core, demonstrating dimensional modeling, staging → intermediate → marts architecture, automated testing, and SCD Type 2 tracking.

## Quick Start

```bash
git clone https://github.com/OssamaTaha/dbt-data-warehouse.git
cd dbt-data-warehouse

# Start PostgreSQL
docker compose up -d

# Generate sample data
cd data_generator && python generate.py && cd ..

# Load data into raw tables
psql -h localhost -p 5434 -U dbt_user -d warehouse -c "\copy raw.customers FROM 'data_generator/sample_data/customers.csv' CSV HEADER"
psql -h localhost -p 5434 -U dbt_user -d warehouse -c "\copy raw.products FROM 'data_generator/sample_data/products.csv' CSV HEADER"
psql -h localhost -p 5434 -U dbt_user -d warehouse -c "\copy raw.orders FROM 'data_generator/sample_data/orders.csv' CSV HEADER"
psql -h localhost -p 5434 -U dbt_user -d warehouse -c "\copy raw.exchange_rates FROM 'data_generator/sample_data/exchange_rates.csv' CSV HEADER"

# Run dbt
cd dbt_project
dbt deps
dbt seed
dbt run
dbt test
dbt docs generate
dbt docs serve
```

## Architecture

```
Sources (CSV) → Staging (views) → Intermediate (views) → Marts (tables)
```

## Key Features

- **Star Schema**: fact_orders, fact_daily_sales, dim_customers (SCD2), dim_products, dim_dates, dim_regions
- **dbt Layers**: staging → intermediate → marts (15+ models)
- **Incremental Models**: fct_orders uses merge strategy for efficiency
- **Schema Tests**: not_null, unique, accepted_values, relationships
- **Custom Tests**: positive amounts, valid dates, no orphan facts
- **SCD Type 2**: Customer dimension with valid_from/valid_to tracking
- **Jinja Macros**: cents_to_dollars, surrogate key generation
- **Seeds & Snapshots**: lookup tables and SCD tracking
- **Exposures**: linked to Streamlit dashboard

## Tech Stack

| Component | Technology |
|-----------|-----------|
| Transformations | dbt-core 1.8+ |
| Database | PostgreSQL 15 |
| Containerization | Docker Compose |
| Data Generation | Python (Faker) |
| Dashboard | Streamlit |

## License

MIT — Built by [Ossama Taha](https://github.com/OssamaTaha)
