SELECT
    customer_id,
    customer_name,
    COUNT(*) AS total_orders,
    SUM(sales) AS total_sales,
    AVG(sales) AS avg_sales,
    MAX(sales) AS max_sale,
    MIN(sales) AS min_sale
FROM sales
GROUP BY customer_id, customer_name;