SELECT
  customer,
  SUM(quantity * price) AS total_spending
FROM `{project}.{dataset}.{table}`
GROUP BY customer
ORDER BY total_spending DESC
LIMIT 10;
