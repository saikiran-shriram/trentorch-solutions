SELECT DISTINCT user_id , COUNT(*) as order_count
FROM orders
GROUP BY user_id;
