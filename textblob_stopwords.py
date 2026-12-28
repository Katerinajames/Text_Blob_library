from nltk.corpus import stopwords
from textblob import TextBlob

stops = stopwords.words('english')
blob = TextBlob('It is an extremely difficult lesson.')

for word in blob.words:
    if word.lower() not in stops:
        print(word, end=" ")









