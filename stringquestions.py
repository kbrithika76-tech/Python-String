a = ["12345", "67890", "45678", "13579"]
b = []
for i in range(0,len(a),2):
    x = int(a[i]) + int(a[i+1][::-1])
    b.append(str(x)[:5])
print(b)
