sentence = 'I completely agree with you'
result = list(map(lambda word: len(word), sentence.split())) #oblicza długość (liczbę liter) każdego słowa z listy i przekazuje wyniki do funkcji list(), tworząc finalną listę [1, 10, 5, 4, 3]

print(f'Text: {sentence}')
print(f'No. of letters in words: {result}')
