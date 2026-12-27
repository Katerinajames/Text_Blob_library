from textblob import TextBlob

# Corrected text
text = "The difficulty to understand the deep meaning of certain poems is immense"

# Create TextBlob object
blob = TextBlob(text)

# Print noun phrases
print("Noun phrases:", blob.noun_phrases)

# Additional useful information
print("\nWords:", blob.words)
print("Sentences:", blob.sentences)
print("Sentiment (Polarity):", blob.sentiment.polarity)

