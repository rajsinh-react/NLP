# import nltk
# from nltk.tokenize import word_tokenize
# from nltk.stem import WordNetLemmatizer
# from nltk.corpus import wordnet
# from nltk import pos_tag


# # "averaged_perceptron_tagger"  is a machone learning model is used to assign the parts of speech for each word
# nltk.download('averaged_perceptron_tagger')
# nltk.download('averaged_perceptron_tagger_eng')


# lemmatizer = WordNetLemmatizer()


# def get_wordnet_pos(treebank_tag):
#     # adjective start with 'J'
#     # verb start with "V"
#     # Noun start with "N"
#     # Adverb start with "R"
    
#     if treebank_tag.startswith('J'):
#         return wordnet.ADJ
#     elif treebank_tag.startswith('V'):
#         return wordnet.VERB
#     elif treebank_tag.startswith('N'):
#         return wordnet.NOUN
#     elif treebank_tag.startswith('R'):
#         return wordnet.ADV
#     else :
#         return wordnet.NOUN
    
    
# def pos_lemmatize(sentance):
#     tokens = word_tokenize(sentance)
#     tagged_word = pos_tag(tokens)
#     lemmatized_word = []
    
#     for word , tag in tagged_word:
#         wn_pos = get_wordnet_pos(tag)
#         lemma = lemmatizer.lemmatize(word,wn_pos)
#         lemmatized_word.append(lemma)
        
#     return lemmatized_word

# text  = 'The children were running faster and  better than their parents'

# print(pos_lemmatize(text))


import nltk
from nltk.tokenize import word_tokenize
from nltk.stem import WordNetLemmatizer
from nltk.corpus import wordnet
from nltk import pos_tag

nltk.download('punkt')
nltk.download('wordnet')
nltk.download('averaged_perceptron_tagger')
nltk.download('averaged_perceptron_tagger_eng')

lemmatizer = WordNetLemmatizer()

def get_wordnet_pos(treebank_tag):
    if treebank_tag.startswith('J'):
        return wordnet.ADJ
    elif treebank_tag.startswith('V'):
        return wordnet.VERB
    elif treebank_tag.startswith('N'):
        return wordnet.NOUN
    elif treebank_tag.startswith('R'):
        return wordnet.ADV
    else:
        return wordnet.NOUN

def pos_lemmatize(sentence):
    tokens = word_tokenize(sentence)
    tagged_words = pos_tag(tokens)

    lemmatized_words = []

    for word, tag in tagged_words:
        wn_pos = get_wordnet_pos(tag)
        lemma = lemmatizer.lemmatize(word, wn_pos)
        lemmatized_words.append(lemma)

    return lemmatized_words

text = "The children were running faster and better than their parents"

print(pos_lemmatize(text))