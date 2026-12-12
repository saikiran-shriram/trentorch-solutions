SELECT o.id AS order_id, u.name AS name
FROM users u
RIGHT JOIN orders o
ON u.id = o.user_id ;
