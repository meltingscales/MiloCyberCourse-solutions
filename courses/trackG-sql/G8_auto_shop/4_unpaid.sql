-- Who still has to pay? Cars that were picked up but not paid for, the highest price first.
-- Tables: jobs, cars, customers. Columns: the customer's name, plate, price
SELECT customers.name, plate, price
FROM jobs
JOIN cars ON jobs.car_id = cars.id
JOIN customers ON cars.customer_id = customers.id
WHERE picked_up IS NOT NULL AND paid_on IS NULL
ORDER BY price DESC;
