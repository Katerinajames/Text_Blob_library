from textblob import Word

synsets = Word("friend").synsets
print(synsets)

for synset in synsets:
    print(synset.definition() + "\n")








