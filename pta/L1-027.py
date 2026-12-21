st = input()
s = set()
for i in range(len(st)):
    if st[i] not in s:
        s.add(st[i])
a = []
for i in s:
    a.append(i)
a.sort(reverse=True)
m = {}
count = 0
for i in a:
    m[i] = count
    count += 1

print("int[] arr = new int[]{", end='')
for i in range(a.__len__()):
    if i == 0:
        print(a[i], end='')
    else:
        print("," + a[i], end='')
print("};")

print("int[] index = new int[]{", end='')
for i in range(len(st)):
    if i == 0:
        print(m[st[i]], end='')
    else:
        print("," + str(m[st[i]]), end='')
print("};")
