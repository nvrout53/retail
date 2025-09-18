select * 
from retail_data
limit 10;


SELECT DATE(InvoiceDate) AS sale_date, SUM(Quantity) AS items_sold
FROM retail_data
GROUP BY sale_date
ORDER BY sale_date;

SELECT
  sale_date,
  items_sold,
  SUM(items_sold) OVER (ORDER BY sale_date) AS running_total
FROM (
  SELECT DATE(InvoiceDate) AS sale_date, SUM(Quantity) AS items_sold
  FROM retail_data
  GROUP BY sale_date
  ORDER BY sale_date
);