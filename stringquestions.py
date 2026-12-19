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
