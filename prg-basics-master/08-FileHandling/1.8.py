total_words = 0

with open('pets.txt', 'r', encoding='utf-8') as file: #Standard UTF-8 obsługuje niemal wszystkie alfabety świata, unikanie błędów na różnych systemach
    for line in file:
        print(line, end="") #zapobiega dodawaniu pustych wierszy
        words = line.split() #dzieli pojedynczą linię tekstu na listę słów, traktując białe znaki (spacje, znaki nowej linii) jako separatory
        total_words += len(words)

print(f"\nNumber of words: {total_words}")
