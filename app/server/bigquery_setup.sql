-- =====================================================
-- Tata CLiQ (Fashion & Luxury) BigQuery Setup
-- =====================================================
-- Cleaned: Removed NeuCard specific tracking columns
-- =====================================================

-- Delete existing tables
DROP TABLE IF EXISTS `ketan-gcp-playground.tata_neu_orders_ketan.customers`;
DROP TABLE IF EXISTS `ketan-gcp-playground.tata_neu_orders_ketan.orders`;

-- =====================================================
-- 1. CUSTOMERS TABLE
-- =====================================================
CREATE OR REPLACE TABLE `ketan-gcp-playground.tata_neu_orders_ketan.customers` (
    customer_id STRING NOT NULL,
    name STRING NOT NULL,
    email STRING,
    phone STRING,
    address STRING,
    city STRING,
    cliq_cash_balance NUMERIC DEFAULT 0,
    neucoins_balance INT64 DEFAULT 0,
    created_date DATE
);

INSERT INTO `ketan-gcp-playground.tata_neu_orders_ketan.customers` VALUES
('CUST001', 'Ketan Raj', 'rajesh.sharma@email.com', '+91-9876543210', '42 MG Road, Koramangala', 'Bangalore', 500.00, 15000, '2024-01-15'),
('CUST002', 'Priya Patel', 'priya.patel@email.com', '+91-9988776655', '15 Linking Road, Bandra', 'Mumbai', 250.00, 8500, '2024-03-20'),
('CUST003', 'Amit Singh', 'amit.singh@email.com', '+91-8877665544', '78 Civil Lines', 'Delhi', 0.00, 3200, '2024-06-10');

-- =====================================================
-- 2. ORDERS TABLE
-- =====================================================
CREATE OR REPLACE TABLE `ketan-gcp-playground.tata_neu_orders_ketan.orders` (
    order_id STRING NOT NULL,
    customer_id STRING NOT NULL,
    order_date DATE,
    product_name STRING,
    category STRING,      -- 'fashion', 'luxury', 'beauty', 'electronics'
    brand STRING, 
    amount NUMERIC,
    order_status STRING,  -- 'delivered', 'shipped', 'processing', 'cancelled', 'return_requested'
    delivery_date DATE,
    tracking_number STRING,
    neucoins_earned INT64,
    payment_method STRING  -- 'neucard', 'upi', 'cliq_cash', 'cod'
);

INSERT INTO `ketan-gcp-playground.tata_neu_orders_ketan.orders` VALUES
-- Rajesh Sharma Orders
('ORD_CL_001', 'CUST001', '2026-01-15', 'Apple iPhone 15 Pro Max', 'electronics', 'apple', 134999.00, 'delivered', '2026-01-17', 'CLQ-EL-9921', 1350, 'neucard'),
('ORD_CL_002', 'CUST001', '2026-01-18', 'Titan Edge Ceramic Watch', 'luxury', 'titan', 14995.00, 'delivered', '2026-01-20', 'CLQ-LX-8812', 150, 'neucard'),
('ORD_CL_003', 'CUST001', '2026-02-01', 'Ray-Ban Aviator Sunglasses', 'luxury', 'rayban', 12500.00, 'processing', NULL, NULL, 125, 'upi'),

-- Priya Patel Orders
('ORD_CL_004', 'CUST002', '2026-01-10', '18KT Diamond Necklace', 'luxury', 'tanishq', 45999.00, 'delivered', '2026-01-14', 'CLQ-JW-1122', 460, 'neucard'),
('ORD_CL_005', 'CUST002', '2026-01-16', 'Matte Lipstick Set', 'beauty', 'mac', 2800.00, 'delivered', '2026-01-19', 'CLQ-BT-4455', 28, 'upi'),
('ORD_CL_006', 'CUST002', '2026-02-03', 'Floral Summer Dress', 'fashion', 'westside', 3200.00, 'shipped', NULL, 'CLQ-FS-7001', 32, 'cliq_cash'),

-- Amit Singh Orders
('ORD_CL_007', 'CUST003', '2026-01-12', 'Ultraboost Running Shoes', 'fashion', 'adidas', 12000.00, 'delivered', '2026-01-15', 'CLQ-FS-5566', 120, 'upi'),
('ORD_CL_008', 'CUST003', '2026-01-19', 'Smart LED Coffee Table', 'home', 'home_finds', 8500.00, 'cancelled', NULL, NULL, 0, 'cod'),
('ORD_CL_009', 'CUST003', '2026-02-04', 'Linen Slim Fit Shirt', 'fashion', 'westside', 2200.00, 'processing', NULL, NULL, 22, 'upi');