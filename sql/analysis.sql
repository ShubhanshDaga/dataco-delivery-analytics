-- Cancelled shipments have a zero risk label but were never observed on time.
CREATE VIEW shipments AS
SELECT id, MIN(placed) AS placed, MIN(mode) AS mode, MIN(region) AS region,
 MIN(segment) AS segment, MIN(late) AS late, SUM(units) AS units,
 ROUND(SUM(amount),2) AS amount, ROUND(SUM(profit),2) AS profit
FROM lines WHERE status <> 'Shipping canceled' GROUP BY id;

CREATE VIEW lanes AS
SELECT region, mode, COUNT(*) AS orders,SUM(late) AS delayed,AVG(late) AS rate,
 ROUND(SUM(amount),2) AS value,
 ROUND(SUM(CASE WHEN late=1 AND profit<0 THEN -profit ELSE 0 END),2) AS loss
FROM shipments GROUP BY region,mode;

-- An order containing several categories counts once within each. Do not sum across categories.
CREATE VIEW category_rates AS
WITH pairs AS (SELECT DISTINCT id, category FROM lines)
SELECT category,COUNT(*) AS orders, SUM(late) AS delayed, AVG(late) AS rate
FROM pairs JOIN shipments USING(id) GROUP BY category ORDER BY rate DESC;
