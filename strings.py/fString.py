template="my name is {} and i am {} years old"

a="Riddish"
a1=20

b="harsh"
b1=19

c="mayuresh"
c1=21

s1=(template.format(c, c1)) #the format function will put the values of c and c1 in the placeholders {} in the template string in the order they are provided
print(s1)

print(f"Hey Good Morning everbody my name is {a} and i am  {a1} years old") #f-string allows you to embed expressions inside string literals, using curly braces {}. The expressions are evaluated at runtime and their results are included in the string.