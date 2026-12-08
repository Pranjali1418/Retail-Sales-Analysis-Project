
from datetime import date

import mysql.connector

from db import add_sale, fetch_all
from reports import (
    business_overview,
    category_performance,
    monthly_revenue,
    top_customers,
    top_products,
)


def show_table(title, rows):
    print(f"\n{title}")
    print("-" * len(title))
    if not rows:
        print("No data found.")
        return
    for row in rows:
        print(" | ".join(f"{key.replace('_', ' ').title()}: {value}" for key, value in row.items()))


def add_sale_prompt():
    customers = fetch_all(
        "SELECT customer_id, first_name, last_name FROM customers ORDER BY customer_id"
    )
    products = fetch_all(
        "SELECT product_id, product_name, unit_price FROM products ORDER BY product_id"
    )
    show_table("Customers (use an ID)", customers)
    show_table("Products (use an ID)", products)
    customer_id = int(input("Customer ID: "))
    product_id = int(input("Product ID: "))
    quantity = int(input("Quantity: "))
    if quantity <= 0:
        raise ValueError("Quantity must be greater than zero.")
    sale_date = input(f"Sale date [YYYY-MM-DD, default {date.today()}]: ").strip()
    if not sale_date:
        sale_date = date.today().isoformat()
    add_sale(customer_id, product_id, quantity, sale_date)
    print("Sale saved.")


def main():
    actions = {
        "1": ("Business overview", lambda: [business_overview()]),
        "2": ("Monthly revenue", monthly_revenue),
        "3": ("Category performance", category_performance),
        "4": ("Top products", top_products),
        "5": ("Top customers", top_customers),
    }
    while True:
        print("\n=== Retail Sales Analytics ===")
        for key, (label, _) in actions.items():
            print(f"{key}. {label}")
        print("6. Add a sale")
        print("0. Exit")
        choice = input("Choose an option: ").strip()
        if choice == "0":
            print("Goodbye!")
            break
        try:
            if choice in actions:
                label, action = actions[choice]
                show_table(label, action())
            elif choice == "6":
                add_sale_prompt()
            else:
                print("Please choose one of the listed options.")
        except (ValueError, mysql.connector.Error) as error:
            print(f"Could not complete that action: {error}")


if __name__ == "__main__":
    main()
