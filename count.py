file=open("text.txt","r")
text=file.read()
words=len(text.split())
sentences=text.count(".")+text.count("?")+text.count("!")
upper=0
lower=0
special=0
for ch in text:
     if ch.isupper():
          upper+=1
     if ch.islower():
          lower+=1
     elif not ch.isdigit() and not ch.isspace():
          special+=1
print("upper case:",upper)
print("lower case:",lower)
print("number of words:",words)
print("number of sentences:",sentences)
print("special character:",special)
file.close()