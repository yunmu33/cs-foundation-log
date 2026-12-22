n, c = input().split()
a = int(n)
l = [c * int(a)]
if a * 5 % 10 >= 5:
    b = a * 0.5 + 1
else:
    b = a * 0.5
for _ in range(int(b)):
    print(l[0])
