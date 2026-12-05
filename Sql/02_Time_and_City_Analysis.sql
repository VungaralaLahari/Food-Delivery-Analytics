
USE food_delivery_analytics;

-- =====================================================
-- FILE 02: TIME AND CITY ANALYSIS
-- =====================================================


-- Q6. How many orders and delayed orders are there
-- in each city tier?
SELECT
    city_tier,
    COUNT(*) AS total_orders,
    SUM(delayed_delivery_flag = 1) AS delayed_orders
FROM food_delivery
GROUP BY city_tier
ORDER BY city_tier;


-- Q7. Which city tier has the highest delay percentage,
-- and what is its average delivery time?
SELECT
    city_tier,
    COUNT(*) AS total_orders,
    SUM(delayed_delivery_flag = 1) AS delayed_orders,
    ROUND(SUM(delayed_delivery_flag = 1) * 100.0 / COUNT(*), 2) AS delay_percentage,
    ROUND(AVG(delivery_time_minutes), 2) AS avg_delivery_time
FROM food_delivery
GROUP BY city_tier
ORDER BY delay_percentage DESC;


-- Q8. How do order volume and delay percentage
-- vary by hour?
SELECT
    order_hour,
    COUNT(*) AS total_orders,
    SUM(delayed_delivery_flag = 1) AS delayed_orders,
    ROUND(SUM(delayed_delivery_flag = 1) * 100.0 / COUNT(*), 2) AS delay_percentage
FROM food_delivery
GROUP BY order_hour
ORDER BY order_hour;


-- Q9. How does delay percentage vary across
-- day-of-week codes and months?

-- Day-of-week analysis
SELECT
    order_day_of_week,
    COUNT(*) AS total_orders,
    SUM(delayed_delivery_flag = 1) AS delayed_orders,
    ROUND(SUM(delayed_delivery_flag = 1) * 100.0 / COUNT(*), 2) AS delay_percentage
FROM food_delivery
GROUP BY order_day_of_week
ORDER BY order_day_of_week;


-- Monthly analysis
SELECT
    order_month,
    COUNT(*) AS total_orders,
    SUM(delayed_delivery_flag = 1) AS delayed_orders,
    ROUND(SUM(delayed_delivery_flag = 1) * 100.0 / COUNT(*), 2) AS delay_percentage
FROM food_delivery
GROUP BY order_month
ORDER BY order_month;


-- Q10. How does delivery performance differ between
-- festival/weekend and non-festival/weekend orders?
SELECT
    festival_or_weekend_flag,
    COUNT(*) AS total_orders,
    SUM(delayed_delivery_flag = 1) AS delayed_orders,
    ROUND(SUM(delayed_delivery_flag = 1) * 100.0 / COUNT(*), 2) AS delay_percentage,
    ROUND(AVG(delivery_time_minutes), 2) AS avg_delivery_time
FROM food_delivery
GROUP BY festival_or_weekend_flag
ORDER BY festival_or_weekend_flag;

