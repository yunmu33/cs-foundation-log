n = int(input())
p = {}
for i in range(0, n):
    a = input().split()
    for j in range(1, int(a[0]) + 1):
        if (int(a[0]) == 1):
            break
        p[a[j]] = 1

m = int(input())
flag = 1
y = 1
x = input().split()
for i in range(0, m):
    if x[i] in p:
        continue
    else:
        p[x[i]] = 1
        flag = 0
        if (y == 1):
            print(x[i], end='')
            y = 0
        else:
            print(" " + x[i], end='')

if flag == 1:
    print("No one is handsome")
