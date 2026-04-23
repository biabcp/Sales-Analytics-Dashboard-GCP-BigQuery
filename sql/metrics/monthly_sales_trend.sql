SELECT
  DATE_TRUNC(date, MONTH) AS month,
  SUM(quantity * price) AS monthly_sales
FROM `{project}.{dataset}.{table}`
GROUP BY month
ORDER BY month;
