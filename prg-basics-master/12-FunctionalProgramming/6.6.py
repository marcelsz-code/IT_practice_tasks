employees = [("Smith", "Lucy"), ("Jones", "Janet"), ("Lee", "Jerry"),
             ("Jackson", "Peter"), ("Johnson", "Rick"),
             ("Lewis", "Terry"), ("Clarke", "Robin")]

# Format each employee's surname in uppercase followed by a comma and first name
formatted_employees = list(map(lambda emp: emp[0].upper() + ", " + emp[1], employees))

#Rekurencja
def print_employees(emp_list):
    if not emp_list:  # Warunek stopu (baza rekurencji)
        return
    print(emp_list[0])          # Wyświetl pierwszy element
    print_employees(emp_list[1:])  # Wywołaj funkcję dla reszty listy

print_employees(formatted_employees)
