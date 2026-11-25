import csv

file_name = 'it_company.csv'

print('GRAPHIC DESIGNERS')
print('=================')

with open(file_name, 'r', encoding='utf-8', newline='') as file: #zapobiega problemom z interpretacją znaków końca linii na różnych systemach operacyjnych.
    reader = csv.DictReader(file) #automatycznie odczytuje pierwszy wiersz pliku jako nagłówki kolumn (Last Name, First Name, Job Title, Email), dzięki czemu do każdego pola w pętli odwołujesz się po jego nazwie, zamiast zgadywać numery indeksów
    for row in reader:
        if row['Job Title'] == 'Graphic Designer':
            print(f"{row['First Name']} {row['Last Name']},{row['Email']}")
