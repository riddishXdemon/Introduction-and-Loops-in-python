sentence=" The python coding is awesome"#You can change the sentence as per you want
vowels=['a','e','i','o','u']
sum=0

for char in sentence:
    if(char in vowels):
        sum=sum+1

print(f"There are {sum} numbers of vowels in this sentence")