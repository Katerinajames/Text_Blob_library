from textblob import Word

word = Word("poor")

print("Sets of Synonyms")
print(word.synsets)

print("Lemmas")
lemmas = word.synsets[0].lemmas()
print(lemmas)

print("Antonyms")
print(lemmas[0].antonyms())











