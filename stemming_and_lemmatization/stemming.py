import nltk
from nltk.stem import PorterStemmer ,LancasterStemmer,SnowballStemmer 

# download punkt model is necessary
# nltk.download('punkt')

porter = PorterStemmer()
lancaster = LancasterStemmer()
snow = SnowballStemmer("english")


words = ['running', 'runner', 'studies', 'happiness','organization','intention','easily', 'fairly']

print("original word :", words)

print('\n Porter stemmer rusults: ')
for w in words:
    print(w,'->', porter.stem(w))
    
print('\n Lancaster stemmer results: ' )
for w in words:
    print(w,'->', lancaster.stem(w))
    
print('\n snowball stemmer rusults')
for w in words:
    print(w,"->",snow.stem(w))