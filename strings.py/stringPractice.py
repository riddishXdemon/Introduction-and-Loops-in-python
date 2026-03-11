name="Riddish Ujwal Bawangade"
#my answer
print(name[0:7])
print(name[8:13])
print(name[14:])

# #harry's answer
print(len(name))
print(name[0])
print(name[-1])


# print("Hello","World")

text=" Python Programming "
print(text[:6])
print(text[-6:])#the string only goes from left to right
print(text[0::2])#this will print every second character from the string

#to reverse a string advance slicing
print(text[::-1])

print(text.strip())
print(text.lstrip())
print(text.rstrip())   
print(text.title())
print(text.count("o"))
print(text.find("o"))

string="123abc"
print(string.isalnum())

sentence="coding in pyhton is fun"
newSentence=sentence.replace("fun","awesome") 
print(newSentence)