from textblob import TextBlob

text = "Python language is a general-purpose programming language."
blob = TextBlob(text)

print("Text:", blob)
print("Noun phrases:", blob.noun_phrases)
print("Words:", blob.words)
print("Sentiment:", blob.sentiment)

