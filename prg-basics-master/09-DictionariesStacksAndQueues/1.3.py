mobile = {
    'OS': 'Android',
    'Brand': 'Samsung',
    'Model': 'Galaxy S24',
    'Storage': '256 GB',
    'RAM': '8 GB',
    'Color': 'Black'
}

for key, value in mobile.items(): #items() - zmienna mobile jest słownikiem (typem dict), a w Pythonie każdy typ danych ma wbudowany zestaw własnych narzędzi — tzw. metod.
    print(f'{key} : {value}')
