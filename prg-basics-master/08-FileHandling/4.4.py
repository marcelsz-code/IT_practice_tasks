file_name = 'it_company.csv'

with open(file_name, 'r', encoding='utf-8') as file:
    lines = file.read().splitlines() #dzieli ją na listę pojedynczych wierszy

for i in range(0, len(lines), 5): #generuje indeksy początkowe kolejnych paczek co 5 elementów
    for line in lines[i:i + 5]: #wycina z listy fragment składający się z maksymalnie 5 kolejnych linii
        print(line)
    input('Press Enter key...')

