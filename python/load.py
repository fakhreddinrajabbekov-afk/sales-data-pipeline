import mysql.connector
import pandas as pd
from getpass import getpass

# Читаем очищенный CSV
df = pd.read_csv("data/cleaned_customers.csv")

# Заменяем пропущенные значения на None
df = df.astype(object).where(pd.notna(df), None)

# Подключаемся к MySQL
connection = mysql.connector.connect(
    host="localhost",
    user="fakh",
    password=getpass("Enter MySQL password: "),
    database="sales_db"
)

cursor = connection.cursor()

# Очищаем таблицу перед повторной загрузкой
cursor.execute("TRUNCATE TABLE customers_cleaned")

# Загружаем данные
query = """
INSERT INTO customers_cleaned
(customer_id, name, city, email)
VALUES (%s, %s, %s, %s)
"""

data = list(df.itertuples(index=False, name=None))

cursor.executemany(query, data)

connection.commit()

print(f"Successfully loaded {cursor.rowcount} rows!")

cursor.close()
connection.close()
