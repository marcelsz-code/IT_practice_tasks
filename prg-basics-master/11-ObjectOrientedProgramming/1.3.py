class TaxiRide:

  def __init__(self, rate_per_km):
    self.rate_per_km = rate_per_km  # stawka za kilometr (np. 2 €)
    self.distance = 0
    self.fare = 0

  def calculate_fare(self, distance):
    self.distance = distance
    self.fare = self.distance * self.rate_per_km

  def print_receipt(self):
    print('=== TAXI RECEIPT ===')
    print(f'Distance: {self.distance} km')
    print(f'Rate: {self.rate_per_km} EUR/km')
    print(f'Fare: {self.fare:.2f} EUR')
    print('====================\n')


def main():
  # Utworzenie dwóch obiektów reprezentujących różne przejazdy
  ride1 = TaxiRide(2)
  ride2 = TaxiRide(3.5)

  # Obliczenie opłaty za oba przejazdy
  ride1.calculate_fare(10)
  ride2.calculate_fare(6)

  # Wydrukowanie paragonów
  ride1.print_receipt()
  ride2.print_receipt()


if __name__ == '__main__':
  main()
