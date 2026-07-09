import gensim.downloader as api
import numpy as np


# load the pre-trained model "word2vec Google News vector" where this model is trained on google
# news data and for each word its giving the vector size of 300 . model is of size 1.5gb
model = api.load('word2vec-google-news-300')

text = 'Machine learning is amazing'

words = [word for word in text.lower().split() if word in model.key_to_index]


if words:
    vector = np.mean([model[word] for word in words ] , axis=0) 
    print('Vector shape: ', vector.shape)
    print('vector [first 20 dimensions] : ', vector[:20])
else:
    print('No words in the model vocabulary')