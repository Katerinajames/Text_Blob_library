# TextBlob Examples

Simple Python examples that demonstrate basic Natural Language Processing (NLP) using the TextBlob library.

## Requirements

- Python 3.7+
- TextBlob library

### Installation

```bash
pip install textblob
python -m textblob.download_corpora
```

---

## 1. text_blob_noun_phrase.py

Extracts noun phrases from a sentence using TextBlob.

### How to Run

```bash
python text_blob_noun_phrase.py
```

### Expected Output

```
Noun phrases: ['deep meaning', 'certain poems']
Words: ['The', 'difficulty', 'to', 'understand', 'the', 'deep', 'meaning', 'of', 'certain', 'poems', 'is', 'immense']
Sentences: [Sentence("The difficulty to understand the deep meaning of certain poems is immense")]
Sentiment (Polarity): 0.0
```

### Description

This script demonstrates how to:

- Create a `TextBlob` object from a text string
- Extract noun phrases using `.noun_phrases`
- Access words, sentences, and basic sentiment analysis

---

## 2. textblob_example.py

A Python program that demonstrates basic Natural Language Processing (NLP) using the TextBlob library.

### How It Works

The program creates a `TextBlob` object from a sentence and then extracts information from the text, such as noun phrases, individual words, and sentiment.

Text used in the example:

> Python language is a general-purpose programming language.

### Features

- Extracts noun phrases with `blob.noun_phrases`
- Splits the text into words with `blob.words`
- Analyzes sentiment with `blob.sentiment`
    - `polarity`: -1.0 (negative) to 1.0 (positive)
    - `subjectivity`: 0.0 (objective) to 1.0 (subjective)

### How to Run

```bash
python textblob_example.py
```

### Expected Output

```
Text: Python language is a general-purpose programming language.
Noun phrases: ['python language', 'general-purpose programming language']
Words: ['Python', 'language', 'is', 'a', 'general-purpose', 'programming', 'language']
Sentiment: Sentiment(polarity=0.0, subjectivity=0.0)
```

The sentiment is neutral because the sentence is factual and does not contain positive or negative words.

---

## 3. textblob_pluralize.py

A Python program that converts a singular English word to its plural form using TextBlob.

### How It Works

The program creates a `Word` object and uses the `.pluralize()` method to get the plural form of the word.

### Features

- Creates a word with `Word("house")`
- Converts singular to plural with `.pluralize()`
- Works with regular and irregular plurals, e.g. `child` -> `children`, `mouse` -> `mice`

### How to Run

```bash
python textblob_pluralize.py
```

### Expected Output

```
The plural of house is houses
```

---

## 4. textblob_sentiment.py

A Python program that analyzes the sentiment of a sentence using TextBlob.

### How It Works

The program creates a `TextBlob` object from a sentence and prints its sentiment.

Text used in the example:

> I love reading detective stories

### Features

- Analyzes sentiment with `blob.sentiment`
    - `polarity`: -1.0 (negative) to 1.0 (positive)
    - `subjectivity`: 0.0 (objective) to 1.0 (subjective)
- Detects positive sentiment from the word `love`

### How to Run

```bash
python textblob_sentiment.py
```

### Expected Output

```
Sentiment(polarity=0.5, subjectivity=0.6)
```

The polarity is positive because of the word `love`, and the subjectivity is high because the sentence expresses a personal opinion.

---

## 5. textblob_naive_bayes.py

A Python program that analyzes sentiment using the Naive Bayes analyzer from TextBlob.

### How It Works

The program creates a `TextBlob` object with `NaiveBayesAnalyzer` and classifies the sentence as positive or negative.

Text used in the example:

> It is a rainy day and fortunately I do not have to go to work!!!!!

### Features

- Uses `NaiveBayesAnalyzer` from `textblob.sentiments`
- Classifies sentiment as `pos` (positive) or `neg` (negative)
- Returns probabilities with `p_pos` and `p_neg`

### How to Run

```bash
python textblob_naive_bayes.py
```

### Expected Output

```
Sentiment(classification='pos', p_pos=0.99, p_neg=0.01)
```

The exact probabilities may vary slightly depending on the TextBlob version. The sentence is classified as positive mainly because of the word `fortunately`.

---

## 6. textblob_pos_tags.py

A Python program that performs Part-of-Speech (POS) tagging using TextBlob.

### How It Works

The program creates a `TextBlob` object and uses `.tags` to identify the part of speech of each word.

Text used in the example:

> Python language is a general-purpose programming language.

### Features

- Identifies parts of speech with `blob.tags`
- Common tags:
    - `NNP`: Proper noun
    - `NN`: Noun
    - `VBZ`: Verb, 3rd person singular present
    - `DT`: Determiner
    - `JJ`: Adjective

### How to Run

```bash
python textblob_pos_tags.py
```

### Expected Output

```
[('Python', 'NNP'), ('language', 'NN'), ('is', 'VBZ'), ('a', 'DT'), ('general-purpose', 'JJ'), ('programming', 'NN'), ('language', 'NN')]
```

---

## 7. textblob_sentences.py

A Python program that splits a text into sentences using TextBlob.

### How It Works

The program creates a `TextBlob` object from a multi-sentence text and uses `.sentences` to split it into individual sentences.

Text used in the example:

> Life is a matter of choices and every choice you make makes you. Happiness is a matter of perspective.

### Features

- Uses triple quotes for multi-line text
- Splits text into sentences with `blob.sentences`
- Returns a list of `Sentence` objects

### How to Run

```bash
python textblob_sentences.py
```

### Expected Output

```
[Sentence("Life is a matter of choices and every choice you make makes you."), Sentence("Happiness is a matter of perspective.")]
```

---

## 8. textblob_words.py

A Python program that splits a sentence into words using TextBlob.

### How It Works

The program creates a `TextBlob` object and uses `.words` to split the sentence into individual words.

Text used in the example:

> Life is a matter of choices and every choice you make makes you

### Features

- Splits text into words with `blob.words`
- Returns a list of words
- Ignores punctuation

### How to Run

```bash
python textblob_words.py
```

### Expected Output

```
['Life', 'is', 'a', 'matter', 'of', 'choices', 'and', 'every', 'choice', 'you', 'make', 'makes', 'you']
```

---

## 9. textblob_synsets.py

A Python program that finds synonyms and antonyms of a word using TextBlob and WordNet.

### How It Works

The program creates a `Word` object for the word `poor`, finds its synsets (sets of synonyms for each meaning), gets the lemmas of the first synset, and then finds its antonyms.

### Features

- Finds all meanings of a word with `word.synsets`
- Gets lemmas with `.lemmas()`
- Finds antonyms with `.antonyms()`
- Example: `poor` -> antonym `rich`

### How to Run

```bash
python textblob_synsets.py
```

### Expected Output

```
Sets of Synonyms
[Synset('poor.a.01'), Synset('poor.a.02'), Synset('poor.a.03'), Synset('poor.a.04'), Synset('poor.a.05'), Synset('poor.a.06'), Synset('poor.n.01'), Synset('poor.s.01')]
Lemmas
[Lemma('poor.a.01.poor')]
Antonyms
[Lemma('rich.a.01.rich')]
```

---

## Project Structure

```
.
├── text_blob_noun_phrase.py
├── textblob_example.py
├── textblob_pluralize.py
├── textblob_sentiment.py
├── textblob_naive_bayes.py
├── textblob_pos_tags.py
├── textblob_sentences.py
├── textblob_words.py
├── textblob_synsets.py
└── README.md
```

## Author

Created as a Python learning exercise.

---

## 10. textblob_definitions.py

A Python program that finds the definitions of a word using TextBlob and WordNet.

### How It Works

The program creates a `Word` object for the word `revolution` and uses `.definitions` to get all its meanings from WordNet.

### Features

- Creates a word with `Word("revolution")`
- Finds definitions with `word.definitions`
- Returns a list of definitions for the different meanings of the word

### How to Run

```bash
python textblob_definitions.py
```

### Expected Output

```
['a drastic and far-reaching change in ways of thinking and behaving', 'the overthrow of a government by those who are governed', 'a single complete turn (axial or orbital)']




```
 ---

## 11. textblob_lemmatize.py

A Python program that lemmatizes a word using TextBlob, converting it to its base form.

### How It Works

The program creates a `Word` object for the word `went` and uses `.lemmatize("v")` to convert it to its base verb form. The `"v"` argument indicates that the word is a verb.

### Features

- Creates a word with `Word("went")`
- Converts a word to its base form with `.lemmatize()`
- Uses `"v"` for verbs, e.g. `went` -> `go`, `ran` -> `run`
- Without an argument, it treats the word as a noun, e.g. `children` -> `child`

### How to Run

```bash
python textblob_lemmatize.py
```

### Expected Output

```
go
```  
   
## Project Structure

```
.
├── text_blob_noun_phrase.py
├── textblob_example.py
├── textblob_pluralize.py
├── textblob_sentiment.py
├── textblob_naive_bayes.py
├── textblob_pos_tags.py
├── textblob_sentences.py
├── textblob_words.py
├── textblob_synsets.py
├── textblob_definitions.py
├── textblob_lemmatize.py
└── README.md
```
---

## 12. textblob_ngrams.py

A Python program that generates n-grams from a sentence using TextBlob.

### How It Works

The program creates a `TextBlob` object and uses `.ngrams()` to generate unigrams (n=1), bigrams (n=2), and trigrams (n=3).

Text used in the example:

> N-grams enhance language processing tasks.

### Features

- Generates unigrams with `blob.ngrams(n=1)`
- Generates bigrams with `blob.ngrams(n=2)`
- Generates trigrams with `blob.ngrams(n=3)`
- N-grams overlap, e.g. `language` appears in multiple bigrams

### How to Run

```bash
python textblob_ngrams.py
```

### Expected Output

```
Unigram
[('N-grams',), ('enhance',), ('language',), ('processing',), ('tasks',)]
Bigram
[('N-grams', 'enhance'), ('enhance', 'language'), ('language', 'processing'), ('processing', 'tasks')]
Trigram
[('N-grams', 'enhance', 'language'), ('enhance', 'language', 'processing'), ('language', 'processing', 'tasks')]
```
## Project Structure

```
.
├── text_blob_noun_phrase.py
├── textblob_example.py
├── textblob_pluralize.py
├── textblob_sentiment.py
├── textblob_naive_bayes.py
├── textblob_pos_tags.py
├── textblob_sentences.py
├── textblob_words.py
├── textblob_synsets.py
├── textblob_definitions.py
├── textblob_lemmatize.py
├── textblob_ngrams.py
└── README.md
```
---

## 13. textblob_spellcheck.py

A Python program that checks the spelling of a word and suggests corrections using TextBlob.

### How It Works

The program creates a `Word` object for the misspelled word `Facail` and uses `.spellcheck()` to get a list of suggested corrections with confidence scores.

### Features

- Creates a word with `Word("Facail")`
- Suggests corrections with `word.spellcheck()`
- Returns each suggestion with a confidence score from 0.0 to 1.0
- The most likely correction is `Facial`

### How to Run

```bash
python textblob_spellcheck.py
```

### Expected Output

```
[('Facial', 0.57), ('Facile', 0.28), ('Facial', 0.14)]
```

The exact confidence scores may vary slightly depending on the TextBlob version.


## Project Structure

```
.
├── text_blob_noun_phrase.py
├── textblob_example.py
├── textblob_pluralize.py
├── textblob_sentiment.py
├── textblob_naive_bayes.py
├── textblob_pos_tags.py
├── textblob_sentences.py
├── textblob_words.py
├── textblob_synsets.py
├── textblob_definitions.py
├── textblob_lemmatize.py
├── textblob_ngrams.py
├── textblob_spellcheck.py
└── README.md
```
---

## 14. textblob_stem.py

A Python program that stems a word using TextBlob, reducing it to its root form by removing its ending.

### How It Works

The program creates a `TextBlob` object, gets its words with `.words`, and uses `.stem()` to stem them.

Word used in the example:

> universities

### Features

- Gets words with `TextBlob("universities").words`
- Stems words with `.stem()`
- Returns a list, e.g. `['univers']`
- Stemming simply cuts the ending, so the result is not always a real word, unlike lemmatization which returns `university`

### How to Run

```bash
python textblob_stem.py
```

### Expected Output

```
['univers']
```
## Project Structure

```
.
├── text_blob_noun_phrase.py
├── textblob_example.py
├── textblob_pluralize.py
├── textblob_sentiment.py
├── textblob_naive_bayes.py
├── textblob_pos_tags.py
├── textblob_sentences.py
├── textblob_words.py
├── textblob_synsets.py
├── textblob_definitions.py
├── textblob_lemmatize.py
├── textblob_ngrams.py
├── textblob_spellcheck.py
├── textblob_stem.py
└── README.md
```
---

## 15. textblob_stopwords.py

A Python program that removes English stopwords from a sentence using NLTK and TextBlob.

### How It Works

The program loads the English stopwords from NLTK, splits the sentence into words with TextBlob, and prints only the words that are not stopwords. It uses `.lower()` so that words with a capital letter, e.g. `It`, are also removed.

Text used in the example:

> It is an extremely difficult lesson.

### Features

- Loads stopwords with `stopwords.words('english')`
- Splits text into words with `blob.words`
- Removes common words such as `it`, `is`, and `an`
- Keeps only words with meaning

### Requirements

```python
import nltk
nltk.download('stopwords')
```

### How to Run

```bash
python textblob_stopwords.py
```

### Expected Output

```
extremely difficult lesson
```
## Project Structure

```
.
├── text_blob_noun_phrase.py
├── textblob_example.py
├── textblob_pluralize.py
├── textblob_sentiment.py
├── textblob_naive_bayes.py
├── textblob_pos_tags.py
├── textblob_sentences.py
├── textblob_words.py
├── textblob_synsets.py
├── textblob_definitions.py
├── textblob_lemmatize.py
├── textblob_ngrams.py
├── textblob_spellcheck.py
├── textblob_stem.py
├── textblob_stopwords.py
└── README.md
```
---

## 16. textblob_friend_synsets.py

A Python program that finds the synsets of a word using TextBlob and WordNet.

### How It Works

The program creates a `Word` object for the word `friend` and uses `.synsets` to get all its meanings from WordNet.

### Features

- Creates a word with `Word("friend")`
- Finds synsets with `word.synsets`
- `n` indicates a noun meaning, `v` indicates a verb meaning
- The word `friend` has 5 noun meanings and 1 verb meaning

### How to Run

```bash
python textblob_friend_synsets.py
```

### Expected Output

```
[Synset('friend.n.01'), Synset('friend.n.02'), Synset('friend.n.03'), Synset('friend.n.04'), Synset('friend.n.05'), Synset('friend.v.01')]
`## Project Structure

```

---

## 17. textblob_friend_definitions.py

A Python program that prints the definitions of all synsets of a word using TextBlob and WordNet.

### How It Works

The program gets the synsets of the word `friend` with `Word("friend").synsets`, prints the list, and then loops through each synset to print its definition with `.definition()`.

### Features

- Gets synsets with `Word("friend").synsets`
- Loops through synsets with a `for` loop
- Prints each definition with `synset.definition()`
- Uses `"\n"` to add a blank line between definitions

### How to Run

```bash
python textblob_friend_definitions.py
```

### Expected Output

```
[Synset('friend.n.01'), Synset('friend.n.02'), Synset('friend.n.03'), Synset('friend.n.04'), Synset('friend.n.05'), Synset('friend.v.01')]

a person you know well and regard with affection and trust

an associate who provides assistance

a person with whom you are acquainted

a person who backs a politician or a team etc.

a member of the Religious Society of Friends founded by George Fox (the Quakers)

be friends with; be on friendly terms with
```

## Project Structure

```
.
├── text_blob_noun_phrase.py
├── textblob_example.py
├── textblob_pluralize.py
├── textblob_sentiment.py
├── textblob_naive_bayes.py
├── textblob_pos_tags.py
├── textblob_sentences.py
├── textblob_words.py
├── textblob_synsets.py
├── textblob_definitions.py
├── textblob_lemmatize.py
├── textblob_ngrams.py
├── textblob_spellcheck.py
├── textblob_stem.py
├── textblob_stopwords.py
├── textblob_friend_synsets.py
├── textblob_friend_definitions.py
└── README.md
```





