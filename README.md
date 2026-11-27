# Sales Data Pipeline

A beginner Data Engineering project demonstrating an ETL pipeline using Python, Pandas, and MySQL.

## Project Overview

This project extracts customer data from a MySQL database, cleans and transforms it using Pandas, and loads the processed data into a separate MySQL table.

## Technologies

- Python
- MySQL
- Pandas
- mysql-connector-python
- SQL

## Project Structure

```text
sales-data-pipeline/
├── data/
│   ├── customers.csv
│   └── cleaned_customers.csv
├── python/
│   ├── extract.py
│   ├── transform.py
│   └── load.py
├── sql/
│   └── create_tables.sql
├── README.md
├── requirements.txt
└── .gitignore
```

## ETL Process

### 1. Extract
Extracts customer data from MySQL and saves it as a CSV file.

### 2. Transform
Cleans the data by:
- Removing duplicate records.
- Removing unnecessary spaces.
- Converting email addresses to lowercase.
- Checking missing values.

### 3. Load
Loads the cleaned data into the `customers_cleaned` MySQL table.

## Installation

Clone the repository:

```bash
git clone YOUR_REPOSITORY_URL
cd sales-data-pipeline
```

Create a virtual environment:

```bash
python3 -m venv venv
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Run the Pipeline

Run each stage in order:

```bash
python python/extract.py
python python/transform.py
python python/load.py
```

The MySQL password is requested securely when connecting.

## Database

Database name: `sales_db`

Main tables:
- `customers`
- `customers_cleaned`

## Project Status

Completed as a beginner Data Engineering portfolio project.
