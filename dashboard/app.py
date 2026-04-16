"""
dbt Data Warehouse — Analytics Dashboard (Demo Mode)
Deployed on Streamlit Community Cloud

Source: https://github.com/OssamaTaha/dbt-data-warehouse
Full pipeline runs via Docker Compose + dbt locally — this dashboard shows
the analytics layer with simulated data for portfolio demonstration.
"""
import streamlit as st
import pandas as pd
import random
from datetime import datetime, timedelta

st.set_page_config(page_title="Warehouse Analytics", page_icon="🏗️", layout="wide")

st.title("dbt Data Warehouse — Analytics Dashboard")
st.caption("Star Schema Design & Transformation with dbt-core")
st.caption("[GitHub Repository](https://github.com/OssamaTaha/dbt-data-warehouse)")

st.info(
    "**Demo Mode** — This dashboard shows the analytics layer for the dbt Data Warehouse project. "
    "The full pipeline runs via `docker compose up` + `dbt run`. Data shown is simulated.",
    icon="ℹ️",
)


@st.cache_data
def generate_data():
    random.seed(42)
    now = datetime.utcnow()

    # Revenue by month
    months = pd.date_range("2025-04-01", "2026-04-01", freq="MS")
    revenue = [{"Month": m.strftime("%Y-%m"), "Revenue": round(random.uniform(80000, 250000), 2),
                "Orders": random.randint(300, 900), "Profit": round(random.uniform(15000, 60000), 2)}
               for m in months]
    rev_df = pd.DataFrame(revenue)

    # Top products
    products = [{"Product": f"Product {chr(65+i)}", "Category": random.choice(["Electronics", "Software", "Services", "Hardware"]),
                 "Revenue": round(random.uniform(10000, 80000), 2), "Units Sold": random.randint(50, 500),
                 "Margin %": round(random.uniform(15, 45), 1)}
                for i in range(15)]
    prod_df = pd.DataFrame(products).sort_values("Revenue", ascending=False)

    # Customer segments
    segments = [{"Segment": s, "Customers": random.randint(80, 200), "Revenue": round(random.uniform(50000, 300000), 2),
                 "Avg Order Value": round(random.uniform(150, 800), 2)}
                for s in ["Enterprise", "SMB", "Individual"]]
    seg_df = pd.DataFrame(segments)

    # Regional breakdown
    regions = [{"Region": r, "Country": c, "Orders": random.randint(50, 300),
                "Revenue": round(random.uniform(20000, 150000), 2)}
               for r, countries in [("Middle East", ["Egypt", "UAE", "Saudi Arabia", "Jordan"]),
                                     ("Europe", ["Germany"])]
               for c in countries]
    reg_df = pd.DataFrame(regions)

    # Customer status
    statuses = [{"Status": s, "Count": random.randint(20, 200)} for s in ["Active", "Loyal", "VIP", "Churned"]]
    stat_df = pd.DataFrame(statuses)

    # Daily sales (last 30 days)
    daily = [{"Date": (now - timedelta(days=i)).strftime("%Y-%m-%d"),
              "Revenue": round(random.uniform(2000, 12000), 2), "Orders": random.randint(10, 60)}
             for i in range(30)]
    daily_df = pd.DataFrame(daily).sort_values("Date")

    return rev_df, prod_df, seg_df, reg_df, stat_df, daily_df


rev_df, prod_df, seg_df, reg_df, stat_df, daily_df = generate_data()

# ── Sidebar ──
page = st.sidebar.radio("Navigation", ["Overview", "Revenue", "Products", "Customers", "Regions", "dbt Models"])

if page == "Overview":
    st.header("Warehouse Overview")

    col1, col2, col3, col4 = st.columns(4)
    total_rev = rev_df["Revenue"].sum()
    total_orders = rev_df["Orders"].sum()
    col1.metric("Total Revenue", f"${total_rev:,.0f}")
    col2.metric("Total Orders", f"{total_orders:,}")
    col3.metric("Avg Order Value", f"${total_rev/total_orders:,.0f}")
    col4.metric("Unique Customers", "487")

    st.divider()
    st.subheader("Revenue Trend (Monthly)")
    st.line_chart(rev_df.set_index("Month")["Revenue"])

    st.divider()
    c1, c2 = st.columns(2)
    with c1:
        st.subheader("Revenue by Segment")
        st.bar_chart(seg_df.set_index("Segment")["Revenue"])
    with c2:
        st.subheader("Customer Status")
        st.bar_chart(stat_df.set_index("Status")["Count"])

elif page == "Revenue":
    st.header("Revenue Analysis")
    st.subheader("Monthly Revenue")
    st.dataframe(rev_df, use_container_width=True, hide_index=True)
    st.line_chart(rev_df.set_index("Month")["Revenue"])

    st.subheader("Daily Sales (Last 30 Days)")
    st.area_chart(daily_df.set_index("Date")["Revenue"])

elif page == "Products":
    st.header("Product Performance")
    st.dataframe(prod_df, use_container_width=True, hide_index=True)
    st.subheader("Top 10 by Revenue")
    st.bar_chart(prod_df.head(10).set_index("Product")["Revenue"])

elif page == "Customers":
    st.header("Customer Analytics")
    col1, col2 = st.columns(2)
    with col1:
        st.subheader("By Segment")
        st.dataframe(seg_df, use_container_width=True, hide_index=True)
    with col2:
        st.subheader("By Status")
        st.dataframe(stat_df, use_container_width=True, hide_index=True)

elif page == "Regions":
    st.header("Regional Breakdown")
    st.dataframe(reg_df, use_container_width=True, hide_index=True)
    st.bar_chart(reg_df.set_index("Country")["Revenue"])

elif page == "dbt Models":
    st.header("dbt Model Layers")
    st.markdown("""
    ### Architecture
    ```
    Sources (raw.orders, raw.products, raw.customers)
         │
         ▼
    ┌─ Staging (views) ─────────────────────────────────┐
    │  stg_orders      — dedup, type cast               │
    │  stg_products    — clean categories               │
    │  stg_customers   — standardize names, segment     │
    │  stg_exchange_rates — currency rates              │
    └──────────────────────┬────────────────────────────┘
                           │
         ▼
    ┌─ Intermediate (views) ────────────────────────────┐
    │  int_orders_enriched — join all staging tables    │
    │  int_customer_lifetime_value — CLV aggregation    │
    │  int_product_performance — product aggregates     │
    └──────────────────────┬────────────────────────────┘
                           │
         ▼
    ┌─ Marts (tables) ─────────────────────────────────┐
    │  fct_orders        — order fact (incremental)     │
    │  fct_daily_sales   — daily aggregates             │
    │  dim_customers     — SCD Type 2                   │
    │  dim_products      — product dimension            │
    │  dim_dates         — generated date dimension     │
    │  dim_regions       — region dimension             │
    └───────────────────────────────────────────────────┘
    ```
    """)

    models = [
        {"Model": "stg_orders", "Layer": "Staging", "Type": "View", "Tests": "unique, not_null, accepted_values"},
        {"Model": "stg_products", "Layer": "Staging", "Type": "View", "Tests": "unique, not_null"},
        {"Model": "stg_customers", "Layer": "Staging", "Type": "View", "Tests": "unique, not_null"},
        {"Model": "int_orders_enriched", "Layer": "Intermediate", "Type": "View", "Tests": "—"},
        {"Model": "fct_orders", "Layer": "Marts", "Type": "Incremental", "Tests": "relationships"},
        {"Model": "fct_daily_sales", "Layer": "Marts", "Type": "Table", "Tests": "not_null"},
        {"Model": "dim_customers", "Layer": "Marts", "Type": "Table", "Tests": "unique, not_null"},
        {"Model": "dim_products", "Layer": "Marts", "Type": "Table", "Tests": "unique, not_null"},
        {"Model": "dim_dates", "Layer": "Marts", "Type": "Table", "Tests": "unique, not_null"},
        {"Model": "dim_regions", "Layer": "Marts", "Type": "Table", "Tests": "unique, not_null"},
    ]
    st.dataframe(pd.DataFrame(models), use_container_width=True, hide_index=True)

st.divider()
st.caption("Built by Ossama Taha | [GitHub](https://github.com/OssamaTaha) | Tech: dbt-core, PostgreSQL, Docker, Jinja, Streamlit")
