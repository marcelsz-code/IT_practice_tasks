translations = {
    'computer': 'komputer',
    'mouse': 'myszka',
    'keyboard': 'klawiatura',
    'printer': 'drukarka'
}

word = input('Enter a word in English: ').strip().lower() #usuwa przypadkowe spacje na początku i końcu wpisu oraz zamienia wielkie litery na małe, dopasowauje się do klucza

if word in translations:
    print(f'Polish translation: {translations[word]}')
else:
    print('Translation is unavailable.')
