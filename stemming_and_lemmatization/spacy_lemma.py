import spacy
nlp = spacy.load('en_core_web_sm')
doc = nlp('The Children are running to the playground')

print([token.lemma for token in doc])