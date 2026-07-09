import spacy

nlp = spacy.load('en_core_web_sm')

text = 'Elon mask works at Google  in Banglore'
doc = nlp(text)


for ent in doc.ents:
    print(ent.text , ent.label_)
    
# using pretrained model
# for this we have to download pip install torch
from transformers import pipeline

ner = pipeline(
    "ner",
    model="dbmdz/bert-large-cased-finetuned-conll03-english",
    aggregation_strategy="simple"
)

print("\nTransformers Output:")
print(ner("Santhini is learning at QSpiders in Bangalore."))