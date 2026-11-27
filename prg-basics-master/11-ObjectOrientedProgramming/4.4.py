from ebook import EBook


def main():
  # i. Utworzenie obiektu e-booka z podaniem tytułu, autora i liczby stron
  book = EBook("The Witcher: The Last Wish", "Andrzej Sapkowski", 288)

  # ii. Otwarcie książki
  book.open()

  # iii. Wyświetlenie statusu książki (startuje na stronie 1)
  book.show_status()

  # iv. Przeczytanie kilku stron (przejście do przodu o 3 strony -> strona 4)
  book.next_page()
  book.next_page()
  book.next_page()

  # v. Ponowne wyświetlenie statusu (powinna widnieć strona 4)
  book.show_status()

  # vi. Zamknięcie książki
  book.close()

  # vii. Próba przeczytania kolejnych stron po zamknięciu książki
  book.next_page()
  book.next_page()


if __name__ == "__main__":
  main()
