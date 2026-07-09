# punctuation means symboles


import string

text = "Hello ! i am very happy & good!,,,,,"

clean =  "".join([chr.lower()  for chr  in text if chr not in string.punctuation])

print(clean)

import re

text1= "Hello ! i have 2 cats"
clean1 = re.sub(r'[^a-zA-Z0-9\s]','',text1)


print(clean1)