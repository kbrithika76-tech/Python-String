26. You are given a list of numeric strings. Reverse the strings at odd indices of the list, and
then add each reversed value to the string at the even index immediately before it. After
adding, if the length of the resulting number is greater than 5, take the first 5 digits and store
it in the corresponding index of a new output list.
Input: input_list = [&quot;12345&quot;, &quot;67890&quot;, &quot;45678&quot;, &quot;13579&quot;]
Output: output_list = [&quot;22221&quot;, &quot;14320&quot;]

27. You are given a list of numeric strings. Multiply the strings at even indices by 2 and
reverse the strings at odd indices. Then concatenate each pair (the even-indexed result
followed by the odd-indexed result). If the resulting string is longer than 6 digits, keep only
the last 6 digits in the output list.
Input: input_list = [&quot;123&quot;, &quot;456&quot;, &quot;789&quot;, &quot;321&quot;]
Output: output_list = [&quot;246654&quot;, &quot;578123&quot;]

28. Given a list of strings, create a chain in which each subsequent string is derived from the
previous string using these rules: if the previous string ends with a vowel, append its length to
the current string; if it ends with a consonant, prepend the current string’s length to it; if it
ends with a number, reverse the current string.
Input: arr = [&quot;hello&quot;, &quot;world&quot;, &quot;code&quot;, &quot;java&quot;]
Output: result = [&quot;hello&quot;, &quot;world5&quot;, &quot;edoc&quot;, &quot;4java&quot;]

29. Given a list of daily temperatures, return a list such that, for each day in the input, it tells
how many days you would have to wait until a warmer temperature. If there is no future day
for which this is possible, put 0 instead.
Input: temperatures = [73, 74, 75, 71, 69, 72, 76, 73]
Output: result = [1, 1, 4, 2, 1, 1, 0, 0]

30. You are given a list of numeric strings. For strings at even indices (0, 2, 4, etc.), append
the length of the string to itself. For strings at odd indices (1, 3, 5, etc.), prepend the length of
the string to itself. If the resulting string exceeds 5 characters, take the first 5 characters and
store it in a new output list.
Input: input_list = [&quot;123&quot;, &quot;4567&quot;, &quot;890&quot;, &quot;12345&quot;]
Output: output_list = [&quot;1233&quot;, &quot;44567&quot;, &quot;8903&quot;, &quot;51234&quot;]

31. Given a string and a list of indices, replace the characters of the string at the given indices
with a specified character.
Input: s = &quot;hello&quot;
indices = [1, 3]
replacement = &quot;*&quot;
Output: result = &quot;h*l*o&quot;

32. Given two lists of strings, interleave them to form a single list. If one list is longer than
the other, append the remaining elements of the longer list at the end.
Input: arr1 = [&quot;a&quot;, &quot;b&quot;, &quot;c&quot;]
arr2 = [&quot;1&quot;, &quot;2&quot;, &quot;3&quot;, &quot;4&quot;]
Output: result = [&quot;a&quot;, &quot;1&quot;, &quot;b&quot;, &quot;2&quot;, &quot;c&quot;, &quot;3&quot;, &quot;4&quot;]

#------26-------------
a = ["12345", "67890", "45678", "13579"]
b = []
for i in range(0,len(a),2):
    x = int(a[i]) + int(a[i+1][::-1])
    b.append(str(x)[:5])
print(b)

#------27-------------
a = ["123", "456", "789", "321"]
b = []
for i in range(0,len(a),2):
    x = str(int(a[i])*2) + a[i+1][::-1]
    b.append(x[-6:])
print(b)

#------28-----------
a = ["hello", "world", "code", "java"]
b = [a[0]]
for i in range(1,len(a)):
    if b[-1][-1] in "aeiou":
        x = a[i] + str(len(b[-1]))
    elif b[-1][-1].isalpha():
        x = str(len(a[i])) + a[i]
    else:
        x = a[i][::-1]
    b.append(x)
print(b)


#----------29---------
a = [73,74,75,71,69,72,76,73]
b = []
for i in range(len(a)):
    count = 0
    for j in range(i+1,len(a)):
        if a[j] > a[i]:
            count = j-i
            break
    b.append(count)
print(b)

#--------------30------------
a = ["123", "4567", "890", "12345"]
b = []
for i in range(len(a)):
    if i % 2 == 0:
        x = a[i] + str(len(a[i]))
    else:
        x = str(len(a[i])) + a[i]
    b.append(x[:5])
print(b)

#---------------31---------------
a = "hello"
b = [1,3]
c = "*"
d = list(a)
for i in b:
    d[i] = c
print("".join(d))


#-------------32-----------
a = ["a","b","c"]
b = ["1","2","3","4"]
c = []
for i in range(max(len(a),len(b))):
    if i < len(a):
        c.append(a[i])
    if i < len(b):
        c.append(b[i])
print(c)
