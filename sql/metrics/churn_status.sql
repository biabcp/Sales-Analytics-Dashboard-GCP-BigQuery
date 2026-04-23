WITH customer_last_order AS (
  SELECT customer, MAX(date) AS last_order_date
  FROM `{project}.{dataset}.{table}`
  GROUP BY customer
)
SELECT
  CASE
    WHEN DATE_DIFF(CURRENT_DATE(), last_order_date, DAY) <= 30 THEN 'Active'
    WHEN DATE_DIFF(CURRENT_DATE(), last_order_date, DAY) <= 60 THEN 'Churning'
    ELSE 'Churned'
  END AS churn_status,
  COUNT(*) AS customers
FROM customer_last_order
GROUP BY churn_status;
