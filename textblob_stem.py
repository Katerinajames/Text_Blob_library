from textblob import TextBlob

words = TextBlob("universities").words
print(words.stem())







