# Vowels Consonants

s="Hello World"
v=sum(c.lower() in "aeiou" for c in s)
print(v,sum(c.isalpha() for c in s)-v)
