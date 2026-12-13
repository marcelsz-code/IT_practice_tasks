import matplotlib.pyplot as plt

temperatures = {"Krakow": 7, "Warszawa": -2, "Sopot": 4, "Koszalin": -1, "Opole": 3}

# Utworzenie dwóch list danych (miast oraz temperatur) za pomocą map()
cities = list(map(lambda item: item[0], temperatures.items())) #temperatures.items() zwraca pełne pary (klucz, wartość) w postaci krotek
temps = list(map(lambda item: item[1], temperatures.items()))

# Tworzenie wykresu słupkowego
plt.bar(cities, temps)

# Dodanie tytułu oraz opisów osi X i Y
plt.title("Temperatures recorded in cities")
plt.xlabel("Cities")
plt.ylabel("Temperature (°C)")

plt.show()
