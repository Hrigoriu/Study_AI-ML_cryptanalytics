Ось **80/20 для "API / Збір даних"** (коротко, але з максимальною користю).

---

## 🎯 Мета

Навчитися отримувати дані з вебсервісу через API та обробляти їх у Python.

---

### 1. Що таке API

* **API** — "міст" між твоїм кодом і чужими даними/сервісами.
* Найпоширеніший тип — **REST API**, який працює через **HTTP-запити**.
* Формати відповіді: найчастіше **JSON** (рідше XML).

---

### 2. Основні типи запитів

| Метод           | Для чого       | Приклад              |
| --------------- | -------------- | -------------------- |
| `GET`           | Отримати дані  | курс валют           |
| `POST`          | Надіслати дані | форма реєстрації     |
| `PUT` / `PATCH` | Оновити дані   | змінити профіль      |
| `DELETE`        | Видалити       | видалити користувача |

---

### 3. Мінімальний Python-запит

```python
import requests

url = "https://api.example.com/data"    # тестове
response = requests.get(url)
data = response.json()
print(data)
--------------------------------------
import requests

url = "https://api.coindesk.com/v1/bpi/currentprice.json"  # публічне API курсу BTC
response = requests.get(url)
data = response.json()
print(data)
print("Привіт! Це мій перший криптоаналіз у Python")
---------------------------------------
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
import requests

url = "https://api.coingecko.com/api/v3/simple/price"
params = {"ids": "bitcoin", "vs_currencies": "usd"}

response = requests.get(url, params=params)
data = response.json()

 # print(data)
print("Ціна BTC:", data["bitcoin"]["usd"])
```

* `requests.get(url)` — відправка GET-запиту
* `.json()` — перетворення відповіді з JSON у Python-об’єкт (list/dict)

---

### 4. Практичні поради

* **Документація** — завжди читай API docs (endpoint’и, параметри, ключі).
* **API ключ** — багато сервісів вимагають ключ (`?apikey=YOUR_KEY`).
* **Параметри запиту**:

```python
params = {"q": "Kyiv", "units": "metric"}
requests.get(url, params=params)
```

* **Обробка помилок**:

```python
if response.status_code == 200:
    print("OK")
else:
    print("Error:", response.status_code)
```

---

### 5. Топ-3 API для навчання

1. **OpenWeatherMap** — погода
2. **CoinGecko** — криптовалюти
3. **JSONPlaceholder** — тестові дані

---

💡 **Міні-алгоритм (80/20)**:

1. Знайди API + документацію.
2. Отримай API ключ (якщо треба).
3. Надішли `GET` запит з параметрами.
4. Перетвори JSON у Python-об’єкти.
5. Збережи або проаналізуй дані.

---
