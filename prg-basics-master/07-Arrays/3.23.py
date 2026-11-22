import MyText

text = "An apple a day keeps the doctor away"

print("Text:", text)
print("Number of words:", MyText.word_count(text))

longest = MyText.words_longest_to_shortest(text)
print("Words from the longest:", end=" ")
print(*longest, sep=",")

alphabetical = MyText.words_alphabetical(text)
print("Words ordered alphabetically:", end=" ")
print(*alphabetical, sep=",")
