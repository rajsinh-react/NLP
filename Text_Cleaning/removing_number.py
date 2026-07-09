text  = "Hello I have 2 cate and 3 dog"

cleaned = "".join([char for char in text if not char.isdigit()])

print(cleaned)

import re

byRe = re.sub(r'[^a-zA-Z\s]','',text)
print(byRe)