--verify row counts

SELECT COUNT(*) AS total_rows
FROM olist.order_items oi
JOIN olist.products p
    ON oi.product_id = p.product_id
JOIN olist.orders o
    ON oi.order_id = o.order_id
JOIN olist.customers c
    ON o.customer_id = c.customer_id
JOIN olist.sellers s
    ON oi.seller_id = s.seller_id
WHERE oi.freight_value IS NOT NULL;


--missing_value_check
SELECT
    COUNT(*) AS total_rows,
    COUNT(*) - COUNT(oi.price) AS missing_price,
    COUNT(*) - COUNT(p.product_weight_g) AS missing_weight,
    COUNT(*) - COUNT(p.product_length_cm) AS missing_length,
    COUNT(*) - COUNT(p.product_height_cm) AS missing_height,
    COUNT(*) - COUNT(p.product_width_cm) AS missing_width,
    COUNT(*) - COUNT(p.product_category_name) AS missing_category,
    COUNT(*) - COUNT(s.seller_state) AS missing_seller_state,
    COUNT(*) - COUNT(c.customer_state) AS missing_customer_state
FROM olist.order_items oi
JOIN olist.products p
    ON oi.product_id = p.product_id
JOIN olist.orders o
    ON oi.order_id = o.order_id
JOIN olist.customers c
    ON o.customer_id = c.customer_id
JOIN olist.sellers s
    ON oi.seller_id = s.seller_id
WHERE oi.freight_value IS NOT NULL;

--duplicate_check

SELECT
    oi.order_id,
    oi.order_item_id,
    COUNT(*) AS duplicate_count
FROM olist.order_items oi
JOIN olist.products p
    ON oi.product_id = p.product_id
JOIN olist.orders o
    ON oi.order_id = o.order_id
JOIN olist.customers c
    ON o.customer_id = c.customer_id
JOIN olist.sellers s
    ON oi.seller_id = s.seller_id
WHERE oi.freight_value IS NOT NULL
GROUP BY oi.order_id, oi.order_item_id
HAVING COUNT(*) > 1;

--invalid Numbrs


SELECT
    COUNT(*) FILTER (WHERE oi.price <= 0) AS invalid_price,
    COUNT(*) FILTER (WHERE oi.freight_value < 0) AS invalid_freight,
    COUNT(*) FILTER (WHERE p.product_weight_g <= 0) AS invalid_weight,
    COUNT(*) FILTER (WHERE p.product_length_cm <= 0) AS invalid_length,
    COUNT(*) FILTER (WHERE p.product_height_cm <= 0) AS invalid_height,
    COUNT(*) FILTER (WHERE p.product_width_cm <= 0) AS invalid_width
FROM olist.order_items oi
JOIN olist.products p
    ON oi.product_id = p.product_id
JOIN olist.orders o
    ON oi.order_id = o.order_id
JOIN olist.customers c
    ON o.customer_id = c.customer_id
JOIN olist.sellers s
    ON oi.seller_id = s.seller_id
WHERE oi.freight_value IS NOT NULL;

--blanks

SELECT
    COUNT(*) FILTER (
        WHERE TRIM(p.product_category_name) = ''
    ) AS blank_category,
    COUNT(*) FILTER (
        WHERE TRIM(s.seller_state) = ''
    ) AS blank_seller_state,
    COUNT(*) FILTER (
        WHERE TRIM(c.customer_state) = ''
    ) AS blank_customer_state
FROM olist.order_items oi
JOIN olist.products p
    ON oi.product_id = p.product_id
JOIN olist.orders o
    ON oi.order_id = o.order_id
JOIN olist.customers c
    ON o.customer_id = c.customer_id
JOIN olist.sellers s
    ON oi.seller_id = s.seller_id
WHERE oi.freight_value IS NOT NULL;

-- Data Quality Summary
-- Original records: 112650
-- Duplicate order items: 0
-- Invalid price values: 0
-- Negative freight values: 0
-- Invalid weight values: 26
-- Invalid length values: 18
-- Invalid height values: 18
-- Invalid width values: 18
-- Total records excluded: 26
-- Original blank categories: 1603
-- Remaining categories labeled Unknown: 1586
-- Final cleaned records: 112624