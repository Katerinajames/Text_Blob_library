
from textblob import TextBlob

text = "I love reading detective stories"
blob = TextBlob(text)

print(blob.sentiment)


