categories = ["Food", "Transport", "Rent", "Entertainment"]
expenses = [500, 150, 1000, 200]

max_expense = max(expenses)
max_index = expenses.index(max_expense) #zwraca indeks, pod którym znajduje się ta kwota
most_expensive_category = categories[max_index]

print(f"Most expensive category: {most_expensive_category} ({max_expense})")
