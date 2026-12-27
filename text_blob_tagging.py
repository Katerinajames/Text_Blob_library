from textblob import TextBlob

text = "Python language is a general-purpose programming language."
blob = TextBlob(text)

print(blob.tags)
