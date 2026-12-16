SELECT u.id , u.name , COUNT(o.id) AS order_count
FROM users u 
LEFT JOIN  orders o
ON u.id = o.user_id
GROUP BY u.id , u.name;
