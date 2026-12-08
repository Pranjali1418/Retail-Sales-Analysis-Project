"""SQL reports used by the sales analytics app."""

from db import fetch_all


def business_overview():
    return fetch_all(
        """SELECT COUNT(*) AS number_of_sales,
                  ROUND(COALESCE(SUM(s.quantity * p.unit_price), 0), 2) AS revenue,
                  COUNT(DISTINCT s.customer_id) AS customers,
                  ROUND(COALESCE(AVG(s.quantity * p.unit_price), 0), 2) AS average_sale
           FROM sales s
           JOIN products p ON p.product_id = s.product_id"""
    )[0]


def monthly_revenue():
    return fetch_all(
        """SELECT DATE_FORMAT(s.sale_date, '%Y-%m') AS month,
                  ROUND(SUM(s.quantity * p.unit_price), 2) AS revenue,
                  SUM(s.quantity) AS items_sold
           FROM sales s JOIN products p ON p.product_id = s.product_id
           GROUP BY DATE_FORMAT(s.sale_date, '%Y-%m')
           ORDER BY month"""
    )


def category_performance():
    return fetch_all(
        """SELECT p.category, SUM(s.quantity) AS items_sold,
                  ROUND(SUM(s.quantity * p.unit_price), 2) AS revenue
           FROM sales s JOIN products p ON p.product_id = s.product_id
           GROUP BY p.category ORDER BY revenue DESC"""
    )


def top_products(limit=5):
    return fetch_all(
        """SELECT p.product_name, p.category, SUM(s.quantity) AS items_sold,
                  ROUND(SUM(s.quantity * p.unit_price), 2) AS revenue
           FROM sales s JOIN products p ON p.product_id = s.product_id
           GROUP BY p.product_id, p.product_name, p.category
           ORDER BY revenue DESC LIMIT %s""",
        (limit,),
    )


def top_customers(limit=5):
    return fetch_all(
        """SELECT CONCAT(c.first_name, ' ', c.last_name) AS customer,
                  COUNT(s.sale_id) AS purchases,
                  ROUND(SUM(s.quantity * p.unit_price), 2) AS total_spend
           FROM customers c JOIN sales s ON s.customer_id = c.customer_id
           JOIN products p ON p.product_id = s.product_id
           GROUP BY c.customer_id, c.first_name, c.last_name
           ORDER BY total_spend DESC LIMIT %s""",
        (limit,),
    )
