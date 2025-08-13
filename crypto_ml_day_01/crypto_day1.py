print("Привіт! Це мій перший криптоаналіз у Python")

# Вектор — кількість монет у портфелі
portfolio = [2, 5, 10]

# Обчислення норми вектора (суми квадратів)
norm = sum([x ** 2 for x in portfolio]) ** 0.5
print(f"Норма портфеля (вектор): {norm:.2f}")

print("===========================================================")

import requests

url = "https://api.coingecko.com/api/v3/coins/markets"
params = {
    'vs_currency': 'usd',
    'order': 'market_cap_desc',
    'per_page': 3,
    'page': 1,
    'sparkline': False
}

response = requests.get(url, params=params)
data = response.json()

for coin in data:
    print(f"{coin['name']} ({coin['symbol']}): ${coin['current_price']}")
