import sys

data = sys.stdin.read().split()
head = data[0]
n = int(data[1])
m = {}
idx = 2
for _ in range(n):
    addr, key, nxt = data[idx], data[idx + 1], data[idx + 2]
    idx += 3
    m[addr] = (int(key), nxt)

seen = set()
keep, drop = [], []
cur = head
while cur != '-1':
    key, nxt = m[cur]
    if abs(key) in seen:
        drop.append(cur)
    else:
        seen.add(abs(key))
        keep.append(cur)
    cur = nxt

for i in keep:
    if i == keep[0]:
        print(i + ' ' + str(m[i][0]) + ' ', end='')
    else:
        print(i, end='')
        print()
        print(i + ' ' + str(m[i][0]) + ' ', end='')
print(-1)

if drop:
    for i in drop:
        if i == drop[0]:
            print(i + ' ' + str(m[i][0]) + ' ', end='')
        else:
            print(i, end='')
            print()
            print(i + ' ' + str(m[i][0]) + ' ', end='')
    print(-1)
