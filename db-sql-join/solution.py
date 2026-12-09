SELECT o.user_id , o.product , u.name
FROM users u
INNER JOIN orders o
ON u.id = o.user_id ;
