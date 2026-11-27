import json
import urllib.request

url = 'https://api.nbp.pl/api/exchangerates/rates/c/eur/last/10/?format=json'
req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})

# 1. Pobranie danych z NBP i zapisanie do euro.json
with urllib.request.urlopen(req) as response:
  json_text = response.read().decode('utf-8')
  with open('euro.json', 'w', encoding='utf-8') as file:
    file.write(json_text)

# 2. Odczyt z pliku euro.json i wyświetlenie tabeli
with open('euro.json', 'r', encoding='utf-8') as file:
  data = json.load(file)

print(f"{'Date':<16}{'Buying Rate':<16}{'Selling Rate'}") #wypisz słowo Date i dopełnij je spacjami z prawej strony tak, aby cała kolumna miała szerokość dokładnie 16 znaków
print('=' * 44)

for rate in data['rates']:
  date = rate['effectiveDate']
  buying = rate['bid']
  selling = rate['ask']
  print(f'{date:<16}{buying:<16.4f}{selling:.4f}')
