medals = [
    {"country": "Denmark", "gold": 2, "silver": 4, "bronze": 6},
    {"country": "Finland", "gold": 5, "silver": 0, "bronze": 4},
    {"country": "USA", "gold": 12, "silver": 5, "bronze": 11},
    {"country": "Peru", "gold": 0, "silver": 1, "bronze": 7}
]

top_countries = list(filter(lambda c: c["gold"] + c["silver"] + c["bronze"] >= 10, medals))

def print_countries(countries):
    if not countries:  # Warunek stopu (lista jest pusta)
        return
    c = countries[0]
    print(f"{c['country']}: {c['gold']},{c['silver']},{c['bronze']}")
    print_countries(countries[1:])  # Wywołanie rekurencyjne dla pozostałych krajów

print("COUNTRIES WITH AT LEAST 10 MEDALS")
print_countries(top_countries)
