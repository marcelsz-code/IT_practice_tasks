import csv


def read_books(file_name):
    with open(file_name, 'r', encoding='utf-8', newline='') as file:
        return list(csv.DictReader(file)) #zamienia wszystkie wiersze na listę słowników


def filter_by_genre(books, genre):
    filtered_books = []

    for book in books:
        if book['Genre'] == genre:
            filtered_books.append(book)

    return filtered_books


def save_books(file_name, books):
    with open(file_name, 'w', encoding='utf-8') as file:
        for book in books:
            line = ','.join(book.values()) #Łączy wszystkie dane o książce (tytuł, autora, gatunek, rok) w jeden wiersz oddzielony przecinkami.
            file.write(line + '\n')


def main(): #funkcja główna spinająca cały program - przechowuje mapowanie gatunków na nazwy plików w słowniku genre_files i w pętli wywołuje po kolei filtrowanie oraz zapis dla każdego gatunku
    source_file = 'books.csv'
    genre_files = {
        'Fantasy': 'books_fantasy.txt',
        'Historical': 'books_historical.txt',
        'Romance': 'books_romance.txt',
        'Classic': 'books_classic.txt'
    }

    all_books = read_books(source_file)

    for genre, target_file in genre_files.items():
        filtered_books = filter_by_genre(all_books, genre)
        save_books(target_file, filtered_books)


if __name__ == '__main__':
    main()
