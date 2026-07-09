import nltk
from nltk.stem import WordNetLemmatizer
from nltk.corpus import wordnet

# nltk.download('wordnet')
# nltk.download('omw-1.4')  # open multilingual wordnet

lemmatizer = WordNetLemmatizer()

print(lemmatizer.lemmatize('running', pos ='v'))
print(lemmatizer.lemmatize('better', pos='a'))