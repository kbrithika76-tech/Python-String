#------------1.Given a string `Mysore`, remove all vowels and print the resultant string--------------------
a="Mysore"
result=""
for i in a:
    if i not in "aeiouAeiou":
        result=result+i
print(result)

#-------------2. Calculate the ASCII value of each character in a string, find the sum, and print if the sum is divisible by both 4 and 5; otherwise, print "NA".---------------------
a="Mysore"
total=0
for i in a:
    total=total+ord(i)
print(total)
if total %4 == 0 or total %5 == 0:
    print("total")         
else:
    print("NA")

#---------------------. Write a program to reverse the string `Bangalore` without using built-in functions.-----------------------------
a = "Bangalore"
rev = ""
for i in a:
    rev = i + rev
print(rev)

#----------Check if the given string `Java` is a palindrome (ignore case).----------
a="java"
rev=a[::-1]
if a==rev:
    print("palindrome")
else:
    print("not palindrome")

#----------Count the number of vowels and consonants in the string `Technology`.------------    
a="Technology"
count=0
vowles=0
for i in a:
    if i not in "aeiouAEIOU":     #if i.isalpha() or not in 'aeiouAEIOU'
        count+=1
    else:
        vowles+=1
print(count)
print(vowles)

#----------Find the first non-repeating character in the string `developer`.-----------
a="developer"
for i in a:
    freq = 0
    for j in a:
        if i == j:
            freq += 1
    if freq == 1:
        print(i)
        break

#-----------------7. Replace every occurrence of `a` in the string `Karnataka` with `@` and print the result.-----------
f="Karnataka"
res=""
for i in f:
    if i=='a':
        res=res+'@'
    else:
        res=res+i
print(res)

#------------ Convert the string `learning` into uppercase and reverse the result.----------
a="learning"
b=a.upper()  
c=b[::-1]
print(b,c)

#---without using bulit in----
a="learning" 
res=""
for i in a:
    if i>='a' and i<='z':
        res=res+chr(ord(i)-32)
rev="" 
for i in res:
    rev=i+res
print("reverse of string:",rev)

#--------Write a method to check if two strings are anagrams. For example, `listen` and `silent`.-------
a = "listen"
b = "silent"
if len(a) == len(b):
    for i in a:
        count1 = 0
        count2 = 0
        for j in a:
            if i == j:
                count1 += 1
        for k in b:
            if i == k:
                count2 += 1
        if count1 != count2:
            print("Not Anagram")
            break
    else:
        print("Anagram")
else:
    print("Not Anagram")


#---------10. Extract all digits from the string `abc123xyz456` and return their sum.----------
a="abc123xyz456"
total=0
for i in a:
    if i>='0' and i<='9':
        total=total+int(i)
print(total)

#---------11. Find the most frequent character in the string `management`. If there’s a tie, return the smallest lexicographically------------
a = "management"
max_count = 0
result = ''
for i in a:
    freq = 0
    for j in a:
        if i == j:
            freq += 1
    if freq > max_count:
        max_count = freq
        result = i
    elif freq == max_count and i < result:
        result = i
print(result)

#------Write a program to remove all duplicate characters from the string `Mississippi`------
a="Mississipp"
res=""
for i in a:
    if i not in res:
        res+=i
print(res)

#------13. Check if the string `Programming` contains only unique characters.
s = "Programming"
for i in s:
    if s.count(i) > 1:
        print("Not Unique")
        break
else:
    print("Unique")

#------14.From the string `hello123world456`, extract numbers, concatenate them, and find their sum (`123 + 456`)
s = "hello123world456"
num = ""
total = 0
for i in s:    
    if i.isdigit():        
        num += i    
    else:        
        if num != "":           
            total += int(num) 
        num = ""
        if num != "":    
            total += int(num)
print(total)

#-----15. Reverse the words in "Hello World from Java" to produce "Java from World Hello".
a = "Hello World from Java"
result = " ".join(a.split()[::-1])
print(result)

#-----16. Find the length of the longest substring without repeating characters in "abcabcbb".
a = "abcabcbb"
max_len = 0
for i in range(len(a)):
    temp = ""
    for j in range(i, len(a)):
        if a[j] in temp:
            break
        temp += a[j]
    max_len = max(max_len, len(temp))
print(max_len)

#-----17. Check whether the string "abcd1234" is alphanumeric.
a = "abcd1234"
flag = True
for i in a:
    if not ((i >= 'a' and i <= 'z') or (i >= 'A' and i <= 'Z') or (i >= '0' and i <= '9')):
        flag = False
        break
if flag:
    print("Alphanumeric")
else:
    print("Not Alphanumeric")

#-----18. Replace spaces in "open ai chat" with underscores (_) to produce "open_ai_chat".
a = "open ai chat"
result = ""
for i in a:
    if i == ' ':
        result = result + '_'
    else:
        result = result + i
print(result)

#-----19. Count the occurrence of each character in "statistics".
a = "statistics"
for i in range(len(a)):
    flag = True
    for k in range(i):
        if a[i] == a[k]:
            flag = False
            break
    if flag:
        freq = 0
        for j in a:
            if a[i] == j:
                freq += 1

        print(a[i], "=", freq)

#-----20. Toggle the case of each character in "AbCdeF" to produce "aBcDEf".
a = "AbCdeF"
result = ""
for i in a:
    if i >= 'a' and i <= 'z':
        result = result + chr(ord(i) - 32)
    elif i >= 'A' and i <= 'Z':
        result = result + chr(ord(i) + 32)
    else:
        result = result + i
print(result)

#-----21. Find the lexicographically smallest and largest substring of length 3 in "welcometojava".
a = "welcometojava"
small = a[0:3]
large = a[0:3]
for i in range(1, len(a) - 2):
    sub = a[i:i+3]
    if sub < small:
        small = sub
    if sub > large:
        large = sub
print("Smallest:", small)
print("Largest:", large)

#-----22. Check whether the string "Abcdef" starts with a vowel and ends with a consonant.
a = "Abcdef"
first = a[0]
last = a[-1]
if first in "aeiouAEIOU" and last not in "aeiouAEIOU":
    print("Valid")
else:
    print("Not Valid")

#-----23. Separate letters and numbers in "level12345" into two different strings and print them.
a = "level12345"
letters = ""
numbers = ""
for i in a:
    if i >= '0' and i <= '9':
        numbers = numbers + i
    else:
        letters = letters + i
print("Letters:", letters)
print("Numbers:", numbers)

#-----24. Find all substrings of the string "abc" and print them.
a = "abc"
for i in range(len(a)):
    for j in range(i + 1, len(a) + 1):
        print(a[i:j])

#-----25. Shift all characters in "HelloWorld" by 2 positions in the ASCII table (e.g., H becomes J).
a = "HelloWorld"
result = ""
for i in a:
    result = result + chr(ord(i) + 2)
print(result)









