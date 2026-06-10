SELECT
    customer_name,
    COUNT(*) AS total_orders,
    SUM(sales) AS total_sales,
    AVG(sales) AS avg_sales
FROM sales
GROUP BY customer_name
ORDER BY total_sales DESC;