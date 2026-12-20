n = int(input())
a = -1
max = -1
x = list(map(int, input().split()))
for i in range(0, n):
    if (x[i] > max):
        max = x[i]
        a = i
print(max, a + 1)
