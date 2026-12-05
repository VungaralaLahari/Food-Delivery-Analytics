CREATE DATABASE food_delivery_analytics;

USE food_delivery_analytics;


USE food_delivery_analytics;

ALTER TABLE cleaned_food_delivery_analytics_dataset
RENAME TO food_delivery;

-- =====================================================
-- FILE 01: DATA VALIDATION AND DELIVERY PERFORMANCE
-- =====================================================


-- Q1. How many records and unique orders are in the dataset?
SELECT
    COUNT(*) AS total_records,
    COUNT(DISTINCT order_id) AS unique_orders
FROM food_delivery;


-- Q2. Are there duplicate order IDs or NULL values?
-- Check duplicate order IDs
SELECT
    order_id,
    COUNT(*) AS duplicate_count
FROM food_delivery
GROUP BY order_id
HAVING COUNT(*) > 1;


-- Check NULL values in important columns
SELECT
    SUM(order_id IS NULL) AS missing_order_ids,
    SUM(delivery_time_minutes IS NULL) AS missing_delivery_times,
    SUM(estimated_delivery_time IS NULL) AS missing_estimated_times,
    SUM(preparation_time_minutes IS NULL) AS missing_preparation_times,
    SUM(delivery_distance_km IS NULL) AS missing_distances,
    SUM(delayed_delivery_flag IS NULL) AS missing_delay_flags,
    SUM(cancellation_flag IS NULL) AS missing_cancellation_flags,
    SUM(refund_flag IS NULL) AS missing_refund_flags
FROM food_delivery;


-- Q3. What are the minimum, maximum and average
-- values of important numerical columns?
SELECT
    MIN(delivery_time_minutes) AS min_delivery_time,
    MAX(delivery_time_minutes) AS max_delivery_time,
    AVG(delivery_time_minutes) AS avg_delivery_time,

    MIN(preparation_time_minutes) AS min_preparation_time,
    MAX(preparation_time_minutes) AS max_preparation_time,
    AVG(preparation_time_minutes) AS avg_preparation_time,

    MIN(delivery_distance_km) AS min_distance,
    MAX(delivery_distance_km) AS max_distance,
    AVG(delivery_distance_km) AS avg_distance,

    MIN(order_value) AS min_order_value,
    MAX(order_value) AS max_order_value,
    AVG(order_value) AS avg_order_value
FROM food_delivery;


-- Q4. What are the total orders, delayed orders,
-- cancelled orders and refunded orders with percentages?
SELECT
    COUNT(*) AS total_orders,
    SUM(delayed_delivery_flag = 1) AS delayed_orders,
    ROUND(SUM(delayed_delivery_flag = 1) * 100.0 / COUNT(*), 2) AS delayed_percentage,
    SUM(cancellation_flag = 1) AS cancelled_orders,
    ROUND(SUM(cancellation_flag = 1) * 100.0 / COUNT(*), 2) AS cancellation_percentage,

    SUM(refund_flag = 1) AS refunded_orders,
    ROUND( SUM(refund_flag = 1) * 100.0 / COUNT(*), 2 ) AS refund_percentage
FROM food_delivery;


-- Q5. What are the average actual delivery time,
-- estimated delivery time and delivery-time difference?
SELECT
    ROUND(AVG(delivery_time_minutes), 2) AS avg_actual_delivery_time,
    ROUND(AVG(estimated_delivery_time), 2) AS avg_estimated_delivery_time,
    ROUND(AVG(delivery_time_difference), 2) AS avg_delivery_time_difference
FROM food_delivery;



