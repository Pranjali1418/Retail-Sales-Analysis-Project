# Retail Sales Analytics with Python and MySQL

A beginner portfolio project that connects a Python command-line app to MySQL and turns retail sales records into useful business reports. It uses core Python, SQL, and Python Database Connectivity (PDBC) with `mysql-connector-python`.

## What it can do

- Show overall revenue, number of sales, customers, and average sale value.
- Report monthly revenue and units sold.
- Compare category performance and rank top products and customers.
- Add a sale from the app and commit it to MySQL.
- Use parameterized SQL queries and close database connections safely.

## Project files

- `schema.sql` creates the database and tables.
- `seed.sql` adds fictional demo customers, products, and sales.
- `config.py` reads database settings from environment variables.
- `db.py` handles connections, queries, and sale inserts.
- `reports.py` contains reusable analytics queries.
- `main.py` provides the interactive menu.

## Requirements

- Python 3.10 or newer
- MySQL Server and MySQL Workbench
- Visual Studio Code with the Python extension

## Setup

1. Open this folder in VS Code.
2. In MySQL Workbench, connect to your local MySQL Server. Open `schema.sql` and run the full script. Then open and run `seed.sql`.
3. In the VS Code terminal, create and activate a virtual environment:

   ```powershell
   python -m venv .venv
   .venv\Scripts\Activate.ps1
   ```

   On macOS/Linux, activate it with `source .venv/bin/activate`.

4. Install the connector:

   ```bash
   pip install -r requirements.txt
   ```

5. Set the MySQL connection details in the terminal. Replace the example password with your own local MySQL password; never commit it to GitHub.

   PowerShell:

   ```powershell
   $env:DB_HOST="localhost"
   $env:DB_PORT="3306"
   $env:DB_USER="root"
   $env:DB_PASSWORD="your_mysql_password"
   $env:DB_NAME="retail_analytics"
   ```

   macOS/Linux:

   ```bash
   export DB_HOST=localhost DB_PORT=3306 DB_USER=root DB_PASSWORD='your_mysql_password' DB_NAME=retail_analytics
   ```

6. Start the app:

   ```bash
   python main.py
   ```

## Try these questions

1. Which month had the highest revenue?
2. Which category generated the most revenue?
3. Which products sold the most items?
4. Who are the highest spending customers?
5. Add a sale, then check whether the reports update.

## How revenue is calculated

Each sale row contains a product ID and quantity. Revenue is calculated in SQL as `quantity * unit_price` by joining `sales` to `products`. That keeps the sample data simple while demonstrating joins, aggregation, grouping, sorting, and parameterized queries.

## Ideas to extend it

- Add a date range filter to the reports.
- Add a city report using the customer table.
- Export a report to CSV with Python's built-in `csv` module.
- Add input checks for customer and product IDs.
- Add a chart after learning a visualization library.

## GitHub description

Python and MySQL retail sales analytics project using PDBC, SQL joins, aggregations, and a command-line reporting menu.

## LinkedIn post draft

I built a Retail Sales Analytics project using Python, MySQL, and Python Database Connectivity (PDBC) as part of my data analytics learning journey.

The app connects to a MySQL database, adds sales records, and reports monthly revenue, category performance, top products, and top customers. I practiced SQL joins and aggregations, parameterized queries, and handling database connections in Python.

Next, I plan to add date filters and export reports to CSV.

#Python #MySQL #DataAnalytics #SQL #LearningByDoing
