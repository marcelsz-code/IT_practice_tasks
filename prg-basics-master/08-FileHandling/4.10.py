import csv

file_name = 'clothing.csv'

with open(file_name, 'r', encoding='utf-8', newline='') as file:
    reader = csv.DictReader(file) #bierze pierwszy wiersz i zamienia każdy kolejny wiersz w słownik (dict), gdzie kluczami są nazwy kolumn, a wartościami dane z danego wiersza
    for row in reader:
        if float(row['Price']) < 60 and int(row['Stock_Quantity']) < 40:
            print(row['Product_Name'], row['Price'], row['Stock_Quantity'])
