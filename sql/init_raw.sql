-- ============================================
-- Raw Schema (source data tables)
-- ============================================
CREATE SCHEMA IF NOT EXISTS raw;

-- Raw orders (loaded from CSV)
CREATE TABLE IF NOT EXISTS raw.orders (
    order_id VARCHAR(50) PRIMARY KEY,
    customer_id VARCHAR(50),
    product_id VARCHAR(50),
    order_date DATE,
    quantity INTEGER,
    discount_pct DECIMAL(5, 2),
    status VARCHAR(20),
    created_at TIMESTAMPTZ DEFAULT NOW()
);

-- Raw products
CREATE TABLE IF NOT EXISTS raw.products (
    product_id VARCHAR(50) PRIMARY KEY,
    product_name VARCHAR(255),
    category VARCHAR(100),
    subcategory VARCHAR(100),
    unit_cost DECIMAL(10, 2),
    unit_price DECIMAL(10, 2)
);

-- Raw customers
CREATE TABLE IF NOT EXISTS raw.customers (
    customer_id VARCHAR(50) PRIMARY KEY,
    customer_name VARCHAR(255),
    email VARCHAR(255),
    phone VARCHAR(50),
    segment VARCHAR(50),
    country VARCHAR(100),
    city VARCHAR(100),
    created_at DATE
);

-- Raw exchange rates
CREATE TABLE IF NOT EXISTS raw.exchange_rates (
    id SERIAL PRIMARY KEY,
    base_currency VARCHAR(3),
    target_currency VARCHAR(3),
    rate DECIMAL(20, 8),
    effective_date DATE
);

-- Indexes
CREATE INDEX IF NOT EXISTS idx_raw_orders_date ON raw.orders(order_date);
CREATE INDEX IF NOT EXISTS idx_raw_orders_customer ON raw.orders(customer_id);
