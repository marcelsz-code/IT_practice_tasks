import re

text = input('Enter text: ')
vowels = re.findall(r'[aeiou]', text, re.IGNORECASE) #laga sprawiająca, że wzorzec ignoruje wielkość liter i dopasowuje zarówno małe (a), jak i wielkie (A) samogłoski
                                                             #re.findall(...) – zwraca listę wszystkich znalezionych samogłosek w tekście
print('Number of vowels:', len(vowels))
