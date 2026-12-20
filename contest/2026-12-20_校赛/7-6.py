n = int(input())
data = list(map(int, input().split()))
data.sort()
p = []
s = set()
x = -1
for i in range(0, n):
    if data[i] not in s:
        s.add(data[i])
        p.append([data[i], 1])
        x += 1
    else:
        p[x][1] += 1

for i in p:
    print(i[0], i[1])
