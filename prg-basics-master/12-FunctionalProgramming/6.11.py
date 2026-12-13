test_results = [
    {"name": "Peter", "result": 27},
    {"name": "Anna", "result": 63},
    {"name": "Robert", "result": 92},
    {"name": "Paul", "result": 46},
    {"name": "Barbara", "result": 52}
]

filtered_students = list(filter(lambda student: 50 <= student["result"] <= 70, test_results)) #każdy element listy test_results jest słownikiem, dlatego wewnątrz funkcji lambda odwołujemy się do liczby punktów za pomocą klucza "result"


def print_students(students):
    if not students:  # Warunek stopu (lista jest pusta)
        return
    student = students[0]
    print(f"{student['name']}: {student['result']}")
    print_students(students[1:])  # Wywołanie rekurencyjne dla pozostałych studentów

print_students(filtered_students)