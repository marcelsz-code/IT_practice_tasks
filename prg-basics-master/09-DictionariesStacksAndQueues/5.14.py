import queue

# Inicjalizacja kolejki (FIFO - First In, First Out)
customer_queue = queue.Queue()
ticket_number = 0

while True:
  print('\n1. Nowy klient (pobierz numerek)')
  print('2. Obsłuż kolejnego klienta')
  print('0. Zakończ program')

  choice = input('Wybierz opcję: ').strip()

  # Dodanie nowego klienta na koniec kolejki
  if choice == '1':
    ticket_number += 1
    customer_queue.put(ticket_number)
    print(f'Wydano bilet nr {ticket_number}. Klient dodany do kolejki.')

  # Pobranie klienta z początku kolejki do obsługi
  elif choice == '2':
    if not customer_queue.empty():
      next_customer = customer_queue.get()
      print(f'Zapraszamy klienta z biletem nr {next_customer}.')
    else:
      print('Kolejka jest pusta – brak klientów do obsługi.')

  elif choice == '0':
    print('Zamykanie systemu obsługi.')
    break

  else:
    print('Nieprawidłowa opcja, spróbuj ponownie.')
