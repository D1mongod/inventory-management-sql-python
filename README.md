# Inventory Management System (SQL + Python)

This project demonstrates a basic integration between **Python** and a **PostgreSQL** database. 
It automates the process of checking stock levels and calculating procurement costs.

## Features
* Connects to a PostgreSQL database using `psycopg2`.
* Fetches real-time inventory data.
* Calculates the amount of stock needed based on a minimum threshold.
* Outputs a formatted purchase list with total costs.

## Technologies Used
* **Python 3.10+**
* **PostgreSQL**
* **psycopg2** library

## How to Setup
1. Install requirements: `pip install -r requirements.txt`
2. Create a table in your PostgreSQL database using the following SQL:
   ```sql
   CREATE TABLE products (
       name VARCHAR(50) PRIMARY KEY,
       stock INTEGER,
       minimum INTEGER,
       price NUMERIC(10, 2)
   );