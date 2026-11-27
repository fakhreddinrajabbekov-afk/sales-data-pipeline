import mysql.connector
import pandas as pd
from getpass import getpass

connection = mysql.connector.connect(
    host="localhost",
    user="fakh",
    password=getpass("Enter MySQL password: "),
    database="sales_db"
)

print("Successfully connected to MySQL!")

query = "SELECT * FROM customers"

df = pd.read_sql(query, connection)

print(df)
df.to_csv("data/customers.csv", index=False, encoding="utf-8-sig")

print("Data successfully saved to CSV!")
connection.close()

