person = {
    "name": "Marek",
    "surname": "Banach",
    "age": 25,
    "hobby": ["swimming", "excursions"],
    "married": True,
    "phone": {"landline": "123444321", "mobile": "777888999"}
}

# i. Wyświetlenie imienia
print("Name:", person["name"])

# ii. Wyświetlenie hobby
print("Hobby:", person["hobby"])

# iii. Wyświetlenie całej zawartości słownika
print("Dictionary:", person)

# iv. Zmiana nazwiska na 'Nowak'
person["surname"] = "Nowak"

# v. Zmiana statusu cywilnego (odwrócenie wartości logicznej)
person["married"] = not person["married"]

# vi. Dodanie nowej pary gender: 'male'
person["gender"] = "male"

# vii. Dodanie nowego hobby: 'bicycle' (do istniejącej listy)
person["hobby"].append("bicycle")

# viii. Dodanie telefonu służbowego do zagnieżdżonego słownika phone
person["phone"]["work"] = "313131444"

# ix. Wyświetlenie całej zawartości słownika w pętli za pomocą items()
print("\nUpdated dictionary:")
for key, value in person.items():
    print(f"{key} : {value}")
