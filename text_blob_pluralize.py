
from textblob import Word

word = Word("house")
pluralized_word = word.pluralize()

print("The plural of %s is %s" % (word, pluralized_word))
