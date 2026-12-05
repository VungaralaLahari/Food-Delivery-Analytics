
USE food_delivery_analytics;

-- =====================================================
-- FILE 04: FINANCIAL AND REFUND ANALYSIS
-- =====================================================

-- Q18. What are the average order value, total delivery
-- fees, discounts and tips?
SELECT
    ROUND(AVG(order_value), 2) AS avg_order_value,
    ROUND(SUM(delivery_fee), 2) AS total_delivery_fees,
    ROUND(AVG(delivery_fee), 2) AS avg_delivery_fee,
    ROUND(SUM(discount_amount), 2) AS total_discounts,
    ROUND(AVG(discount_amount), 2) AS avg_discount,
    ROUND(SUM(tip_amount), 2) AS total_tips,
    ROUND(AVG(tip_amount), 2) AS avg_tip
FROM food_delivery;


-- Q19. How do order value and final amount paid
-- differ between delayed and non-delayed orders?
SELECT
    delayed_delivery_flag,
    COUNT(*) AS total_orders,
    ROUND(AVG(order_value), 2) AS avg_order_value,
    ROUND(AVG(final_amount_paid), 2) AS avg_final_amount_paid
FROM food_delivery
GROUP BY delayed_delivery_flag
ORDER BY delayed_delivery_flag;


-- Q20. What are the refund and cancellation patterns,
-- including delayed-and-refunded orders,
-- cancelled-and-refunded orders, and refund percentages
-- by city tier?

-- Overall flag combinations
SELECT
    delayed_delivery_flag,
    cancellation_flag,
    refund_flag,
    COUNT(*) AS total_orders
FROM food_delivery
GROUP BY delayed_delivery_flag, cancellation_flag, refund_flag
ORDER BY delayed_delivery_flag, cancellation_flag, refund_flag;


-- Refund percentage by city tier
SELECT
    city_tier, COUNT(*) AS total_orders, SUM(refund_flag = 1) AS refunded_orders,
    ROUND( SUM(refund_flag = 1) * 100.0 / COUNT(*), 2) AS refund_percentage
FROM food_delivery
GROUP BY city_tier
ORDER BY city_tier;

