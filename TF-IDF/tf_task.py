from sklearn.feature_extraction.text import CountVectorizer
import pandas as pd
import numpy as np

sentences = [
    'The cake was delicious and fresh',
    'The bread was fresh and soft',
    'Fresh cake and bread every day'
]

vectorizer = CountVectorizer()

X = vectorizer.fit_transform(sentences)
df = pd.DataFrame(X.toarray())

print('BON : ')
print(df, end='\n')

df_tf = df.div(df.sum(axis=1), axis= 0)
print("TF normalized : ")
print(df_tf)