capacity = 500
tolerance = 2
bottles = [508, 500, 512, 499, 492, 511, 503, 476, 501, 509]


def is_incorrect(cap, tol): # Funkcja wyższego rzędu zwracająca filtr dla butelek spoza dopuszczalnej tolerancji
    margin = cap * (tol / 100)
    return lambda vol: vol < cap - margin or vol > cap + margin #wyłapuje butelki napełnione poniżej 490 ml lub powyżej 510 ml.

incorrect_bottles = list(filter(is_incorrect(capacity, tolerance), bottles)) #wybiera wyłącznie nieprawidłowo napełnione
incorrect_percentage = round((len(incorrect_bottles) / len(bottles)) * 100)

print(f"Bottle capacity:    {capacity}ml")
print(f"Filling tolerance:  {tolerance}%")
print(f"Filled bottles:     {','.join(map(str, bottles))}") #bez [' ']
print(f"Incorrectly filled: {incorrect_percentage}%")
