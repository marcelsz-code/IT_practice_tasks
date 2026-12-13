temperatures = {"Krakow": 7, "Warszawa": -2, "Sopot": 4, "Koszalin": -1, "Opole": 3}

# Filter towns with positive temperatures (> 0) using filter() and a lambda function
positive_cities = list(filter(lambda city: temperatures[city] > 0, temperatures)) #dla każdego miasta pobiera ze słownika przypisaną mu wartość

print(f"Cities with positive temperatures: {' '.join(positive_cities)}") #bez [' ']
