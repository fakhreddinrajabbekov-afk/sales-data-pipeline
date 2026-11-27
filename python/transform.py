import pandas as pd

# Читаем исходный CSV
df = pd.read_csv("data/customers.csv")

print("Original data:")
print(df)

# Удаляем дубликаты
df = df.drop_duplicates()

# Удаляем лишние пробелы
df["name"] = df["name"].str.strip()
df["city"] = df["city"].str.strip()

# Приводим email к нижнему регистру
df["email"] = df["email"].str.strip().str.lower()

# Проверяем пропущенные значения
print("\nMissing values:")
print(df.isnull().sum())

# Сохраняем очищенные данные
df.to_csv(
    "data/cleaned_customers.csv",
    index=False,
    encoding="utf-8-sig"
)

print("\nData cleaning completed!")
