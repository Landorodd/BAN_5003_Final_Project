
SELECT
    oi.order_id,
    oi.order_item_id,
    oi.price,
    oi.freight_value,
    CASE
        WHEN TRIM(p.product_category_name) = ''
        OR p.product_category_name IS NULL
        THEN 'Unknown'
        ELSE p.product_category_name
    END AS product_category_name,
    p.product_weight_g,
    p.product_length_cm,
    p.product_height_cm,
    p.product_width_cm,
    s.seller_state,
    c.customer_state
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
AND p.product_weight_g > 0
AND p.product_length_cm > 0
AND p.product_height_cm > 0
AND p.product_width_cm > 0;
