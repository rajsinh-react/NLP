from sklearn.feature_extraction.text import TfidfVectorizer

corpus =[
    'I love Python and AI',
    'Python is great for data science',
    "AI will shape the future"
    
]

vectorizer = TfidfVectorizer()


tfidf_matrix = vectorizer.fit_transform(corpus)

print('TF-TDF values:  ')
print(tfidf_matrix)


print('\n IF-TDF values in matrix form: ')
print(tfidf_matrix.toarray())

print('\n idf values:')
for ele1, ele2 in zip(vectorizer.get_feature_names_out(),vectorizer.idf_):
    print(ele1,": ", ele2)  # idf value for each vocabulary
    
print('\n vocabulary indexes: ')
print(vectorizer.vocabulary_)