basic_data = {
    "name": "Barbara",
    "age": 21
}

advanced_data = {
    "status": "student",
    "married": False,
    "interest": ["reading", "swimming"]
}

person = basic_data | advanced_data #operator, który tworzy zupełnie nowy słownik, łącząc pary klucz–wartość z obu słowników
print(person)
