import csv

provinces = {}
counts = {}

# Wczytanie województw z pliku province.csv
with open('province.csv', mode='r', encoding='utf-8') as file:
  reader = csv.DictReader(file)
  for row in reader:
    letter = row['Letter'].strip() #program wyciąga samą literę
    provinces[letter] = row['Name'].strip()
    counts[letter] = 0 #tworzy w drugim słowniku (counts) licznik dla tej litery i ustawia go na 0

# Zliczanie pojazdów z pliku vehicle.txt
with open('vehicle.txt', mode='r', encoding='utf-8') as file:
  for line in file:
    plate = line.strip() #pozostawia czysty zapis tablicy
    if plate:
      first_letter = plate[0]
      if first_letter in counts: #sprawdza, czy pobrana litera istnieje jako klucz w słowniku counts
        counts[first_letter] += 1

# Wyświetlenie wyników
for letter, name in provinces.items():
  print(f'{name}: {counts[letter]}')
