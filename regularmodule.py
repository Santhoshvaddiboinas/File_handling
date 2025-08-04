#match
#Search
#findall
#split
#sub(rename)
import re
line="petcat I like pet:cows I love cows"
mat = re.match(r"pet\w\w\w", line)
print(mat.group(0))
print(mat.start())
print(mat.end())

import re
line="pet:cat I like pet:cows I love cows"
mat=re.findall(r"pet:\w+",line)
print(mat)

import re
StrPatt='^s....a$'
pystr='subba'
pyresult=re.match(StrPatt,pystr)
if pyresult:
  print("Match Found")
else:
  print("Match Not Found")

import re
line="welcome to the python and the python is easy language"
a=re.search(r"\w+ \w+ \w+ python \w+ \w+ ",line)
print(a)

import re
line="the python is easy language and welcome to the python "
a=re.search(r"\w+ python \w+ \w+ ",line)
print(a)


import re
line="the python is easy language and welcome to the python "
a=re.sub(r"python","java",line)
print(a)