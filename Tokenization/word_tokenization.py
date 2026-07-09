text = 'Hello ! how are you ? i am fine '
print(text.split())


import nltk
from nltk.tokenize import word_tokenize
# nltk.download('punkt')
# nltk.download('punkt_tab')
text = "Hello, how'😊 are you today?"

print(word_tokenize(text))