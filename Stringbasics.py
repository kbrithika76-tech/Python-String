a="pythonprogrammming"
print(len(a))

a="python"
print("Uppercase of word : ",a.upper())

a="python"
print("lowercase of word : ",a.lower())

a="python"
print(a[::-1])

a="python"
count=0
for i in a:
    if i in "aeiouAEIOU":  
        count+=1
print(count)

a="python"
count=0
for i in a:
    if i not in "aeiouAEIOU":     #if i.isalpha() or not in 'aeiouAEIOU'
        count+=1
print(count)

a="python"
rev=a[::-1]
if a==rev:
    print("palindrome")
else:
    print("not palindrome")


a="python programming"
b=a.split()
print("number of words in a string : ",len(b))

a="python programming"
w="p"
rep="A"
print("Replace the word : ",a.replace(w,rep)) 

a="python programming"
w="o"
print("count the occurance :",a.count(w) )