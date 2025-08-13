''' 
* **list ** = список, змінний, впорядкований (`[ ]`).
* **dict ** = словник, змінний, зберігає пари "ключ: значення"  (`{ "xxx": "xxx"}`).
* **tuple ** = кортеж, незмінний, впорядкований (`()`).
* `sum()` → сума чисел у списку.
* `len()` → кількість елементів.
* Середнє = `sum(список) / len(список)`.
'''

# Список
numbers = [10, 20, 30, 40, 50]
print("Сума:", sum(numbers))
print("Середнє:", sum(numbers) / len(numbers))

# Словник
person = {"ім'я": "Олексій", "вік": 25, "місто": "Київ"}
print(person["ім'я"])
print(person["вік"])
print(person["місто"])

# Кортеж
coords = (50.45, 30.52)
print(coords[0])  # 50.45
# coords[0] = 55 → помилка, бо tuple незмінний
len({"a": 1, "b": 2})
print("Кількість елементів у словнику:", len({"a": 1, "b": 2}))  # Виведе 2

#=========================================================================================
import pandas as pd

# --- Створюємо DataFrame і зберігаємо в people.csv ---
data = {
    'Name': ['Alice', 'Bob', 'Charlie'],
    'Age': [25, 30, 35],
    'City': ['Kyiv', 'Lviv', 'Odesa']
}
df = pd.DataFrame(data)
print(df)
print(df.describe())

# Додаємо стовпець і зберігаємо у people.csv
df['Salary'] = [1000, 1500, 2000]
df.to_csv('people.csv', index=False)
# ---------------------------------------------

# --- Читаємо саме той файл, який ми записали ---
try:
    df = pd.read_csv("people.csv")  # <- ЗАМІНА: було "data.csv"
except FileNotFoundError:
    print("Файл people.csv не знайдено. Перевірте шлях або запустіть частину з записом файлу.")
    raise

# Для зручності нормалізуємо назви стовпців у нижній регістр
df.columns = df.columns.str.lower()  # тепер 'name', 'age', 'city', 'salary'

# Перші рядки
print(df.head())
# Останні рядки
print(df.tail())

# Інформація про таблицю (без print — info сама друкує)
df.info()
print(df.describe())

# Тепер звернення до назв у нижньому регістрі працює
print(df["name"])
print(df[["name", "age"]])

# Фільтрація та сортування
print(df[df["age"] > 30])
print(df.sort_values(by="age", ascending=False))

# Додавання нового стовпця та групування
df["age_in_5_years"] = df["age"] + 5
print(df.groupby("city")["age"].mean())

#--------------------------------------------------
import numpy as np
a = np.array([2, 3])
b = np.array([4, 5])
print(np.dot(a, b))  # 23
#--------------------------------------------------
import requests

url = "https://jsonplaceholder.typicode.com/posts/1"
response = requests.get(url)
print(response.json())
print("Дані з API отримано успішно.")

#--------------------------------------------------

import requests


def get_binance_btc_price():
    url = "https://api.binance.com/api/v3/ticker/price?symbol=BTCUSDT"
    response = requests.get(url)
    data = response.json()
    return float(data["price"])


def get_bybit_btc_price():
    url = "https://api.bybit.com/v5/market/tickers?category=spot&symbol=BTCUSDT"
    response = requests.get(url)
    data = response.json()
    return float(data["result"]["list"][0]["lastPrice"])


def get_okx_btc_price():
    url = "https://www.okx.com/api/v5/market/ticker?instId=BTC-USDT"
    response = requests.get(url)
    data = response.json()
    return float(data["data"][0]["last"])


if __name__ == "__main__":
    try:
        binance_price = get_binance_btc_price()
        bybit_price = get_bybit_btc_price()
        okx_price = get_okx_btc_price()

        print("📊 Поточна ціна BTC:")
        print(f"Binance: {binance_price} USDT")
        print(f"Bybit:   {bybit_price} USDT")
        print(f"OKX:     {okx_price} USDT")

    except Exception as e:
        print("❌ Помилка отримання даних:", e)
#=========================================================================================
