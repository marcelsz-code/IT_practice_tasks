#Liczba słów w tekście
def word_count(text):
    words = text.split()
    return len(words)

#Tablica słów uporządkowana od najdłuższego do najkrótszego
def words_longest_to_shortest(text):
    words = text.split()
    return sorted(words, key=len, reverse=True) #sortuje słowa według ich długości malejąco

#Tablica słów uporządkowana alfabetycznie
def words_alphabetical(text):
    words = text.split()
    return sorted(words, key=str.lower) #sortuje je alfabetycznie bez względu na wielkość liter
#wskazuje, według jakiej cechy ma ustawiać elementy w kolejności