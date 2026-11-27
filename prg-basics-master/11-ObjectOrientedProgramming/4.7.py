import statistics


class Statistics:

  def __init__(self):
    self.numbers = []

  # i. Dodanie kolejnej liczby wczytanej z klawiatury do tablicy
  def add_number(self):
    number = float(input("Enter a number: "))
    self.numbers.append(number)

  # ii. Wyświetlenie wszystkich liczb oddzielonych spacją
  def display_numbers(self):
    print("Numbers:", " ".join(str(num) for num in self.numbers))

  # iii. Wyznaczenie największej liczby
  def get_max(self):
    return max(self.numbers)

  # iv. Wyznaczenie najmniejszej liczby
  def get_min(self):
    return min(self.numbers)

  # v. Obliczenie średniej arytmetycznej
  def get_mean(self):
    return sum(self.numbers) / len(self.numbers)

  # vi. Obliczenie mediany
  def get_median(self):
    return statistics.median(self.numbers)

  # vii. Wydrukowanie wszystkich obliczonych statystyk
  def print_statistics(self):
    if not self.numbers:
      print("The set of numbers is empty.")
      return

    print("\n--- STATISTICS ---")
    print(f"Minimum: {self.get_min()}")
    print(f"Maximum: {self.get_max()}")
    print(f"Arithmetic mean: {self.get_mean():.2f}")
    print(f"Median: {self.get_median()}")


def main():
  stats = Statistics()

  # Wczytanie 5 liczb z klawiatury (wpisz kolejno: 12, 37, 6, 9, 17)
  for _ in range(5):
    stats.add_number()

  stats.display_numbers()
  stats.print_statistics()


if __name__ == "__main__":
  main()
