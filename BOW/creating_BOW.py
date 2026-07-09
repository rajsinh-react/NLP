from sklearn.feature_extraction.text import CountVectorizer

sentences =[
    'The cake was delicious and fresh',
    'The bread was fresh and soft',
    'Fresh cake and bread every day'
]

vectorizer = CountVectorizer()

x = vectorizer.fit_transform(sentences)
print(x)
print('-'*60)
print(vectorizer.get_feature_names_out())
print('-'*60)
print(x.toarray())