data = input().split(' ', 1)
a = data[0]
b = data[1]
count = '?'
if a.isdigit() and 1 <= int(a) <= 1000:
    a = int(a)
else:
    a = '?'
if b.isdigit() and 1 <= int(b) <= 1000:
    b = int(b)
else:
    b = '?'
if a != '?' and b != '?':
    count = a + b
print(str(a), '+', str(b), '=', str(count))
