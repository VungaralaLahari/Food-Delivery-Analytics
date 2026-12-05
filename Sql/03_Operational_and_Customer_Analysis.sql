
USE food_delivery_analytics;

-- =====================================================
-- FILE 03: OPERATIONAL AND CUSTOMER ANALYSIS
-- =====================================================


-- Q11. How do average delivery time and delay percentage
-- vary across delivery-distance ranges?
SELECT
    CASE
        WHEN delivery_distance_km < 10 THEN '0-10 km'
        WHEN delivery_distance_km < 20 THEN '10-20 km'
        WHEN delivery_distance_km < 30 THEN '20-30 km'
        ELSE '30+ km'
    END AS distance_range,
    COUNT(*) AS total_orders,
    ROUND(AVG(delivery_time_minutes), 2) AS avg_delivery_time,
    SUM(delayed_delivery_flag = 1) AS delayed_orders,
    ROUND( SUM(delayed_delivery_flag = 1) * 100.0 / COUNT(*), 2) AS delay_percentage
FROM food_delivery
GROUP BY distance_range
ORDER BY MIN(delivery_distance_km);


-- Q12. How does restaurant preparation time relate
-- to delivery time and reported delays?
SELECT
    CASE
        WHEN preparation_time_minutes < 15 THEN '5-14 min'
        WHEN preparation_time_minutes < 25 THEN '15-24 min'
        WHEN preparation_time_minutes < 35 THEN '25-34 min'
        WHEN preparation_time_minutes < 45 THEN '35-44 min'
        ELSE '45+ min'
    END AS preparation_time_range,
    COUNT(*) AS total_orders,
    ROUND(AVG(delivery_time_minutes), 2) AS avg_delivery_time,
    ROUND(AVG(preparation_time_minutes), 2) AS avg_preparation_time,
    SUM(delayed_delivery_flag = 1) AS delayed_orders,
    ROUND( SUM(delayed_delivery_flag = 1) * 100.0 / COUNT(*), 2) AS delay_percentage
FROM food_delivery
GROUP BY preparation_time_range
ORDER BY MIN(preparation_time_minutes);


-- Q13. How do traffic and weather scores relate
-- to average delivery time?

-- Traffic analysis
SELECT
    ROUND(traffic_level_score, 0) AS traffic_score,
    COUNT(*) AS total_orders,
    ROUND(AVG(delivery_time_minutes), 2) AS avg_delivery_time
FROM food_delivery
GROUP BY ROUND(traffic_level_score, 0)
ORDER BY traffic_score;


-- Weather analysis
SELECT
    ROUND(weather_severity_score, 0) AS weather_score,
    COUNT(*) AS total_orders,
    ROUND(AVG(delivery_time_minutes), 2) AS avg_delivery_time
FROM food_delivery
GROUP BY ROUND(weather_severity_score, 0)
ORDER BY weather_score;


-- Q14. How does delivery partner experience relate
-- to delivery time and reported delays?
SELECT
    CASE
        WHEN delivery_partner_experience_years < 1 THEN 'Below 1 year'
        WHEN delivery_partner_experience_years < 3 THEN '1-2 years'
        WHEN delivery_partner_experience_years < 5 THEN '3-4 years'
        ELSE '5+ years'
    END AS experience_group,
    COUNT(*) AS total_orders,
    ROUND(AVG(delivery_time_minutes), 2) AS avg_delivery_time,
    SUM(delayed_delivery_flag = 1) AS delayed_orders,
    ROUND(SUM(delayed_delivery_flag = 1) * 100.0 / COUNT(*), 2) AS delay_percentage
FROM food_delivery
GROUP BY experience_group
ORDER BY MIN(delivery_partner_experience_years);


-- Q15. How does delivery efficiency score relate
-- to delivery time?
SELECT
    ROUND(delivery_efficiency_score, 0) AS efficiency_score,
    COUNT(*) AS total_orders,
    ROUND(AVG(delivery_time_minutes), 2) AS avg_delivery_time
FROM food_delivery
GROUP BY ROUND(delivery_efficiency_score, 0)
ORDER BY efficiency_score;


-- Q16. How do restaurant, delivery partner and
-- customer ratings differ between delayed and
-- non-delayed orders?
SELECT
    delayed_delivery_flag,
    COUNT(*) AS total_orders,
    ROUND(AVG(restaurant_rating), 2) AS avg_restaurant_rating,  ROUND(AVG(delivery_partner_rating), 2) AS avg_partner_rating,
    ROUND(AVG(customer_rating), 2) AS avg_customer_rating
FROM food_delivery
GROUP BY delayed_delivery_flag
ORDER BY delayed_delivery_flag;


-- Q17. How do premium customers, promo-code usage
-- and customer loyalty relate to reported delays?

-- Premium customer analysis
SELECT
    premium_customer_flag,
    COUNT(*) AS total_orders,
    SUM(delayed_delivery_flag = 1) AS delayed_orders,
    ROUND(SUM(delayed_delivery_flag = 1) * 100.0 / COUNT(*), 2) AS delay_percentage
FROM food_delivery
GROUP BY premium_customer_flag;


-- Promo-code analysis
SELECT
    promo_code_used,
    COUNT(*) AS total_orders,
    SUM(delayed_delivery_flag = 1) AS delayed_orders,
    ROUND(SUM(delayed_delivery_flag = 1) * 100.0 / COUNT(*), 2) AS delay_percentage
FROM food_delivery
GROUP BY promo_code_used;


-- Customer loyalty analysis
SELECT
    ROUND(customer_loyalty_score, 0) AS loyalty_score,
    COUNT(*) AS total_orders,
    SUM(delayed_delivery_flag = 1) AS delayed_orders,
    ROUND(SUM(delayed_delivery_flag = 1) * 100.0 / COUNT(*), 2) AS delay_percentage
FROM food_delivery
GROUP BY ROUND(customer_loyalty_score, 0)
ORDER BY loyalty_score;

