import json

# Open the JSON file in read mode
with open('computer.json', 'r', encoding='utf-8') as file:
  # Load the data from the JSON file into a variable
  data = json.load(file)

# Print the JSON data
for key, value in data.items(): # zwraca ze słownika pary klucz–wartość, które w każdym obiegu przypisywane są odpowiednio do zmiennych key oraz value
  print(key, ':', value)
