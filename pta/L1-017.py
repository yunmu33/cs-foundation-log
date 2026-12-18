n = input()
count = 0
for i in range(0, len(n)):
    if (n[i] == '2'):
        count += 1
if n[0] == '-':
    if int(n[len(n) - 1]) % 2 == 0:
        a = count / (len(n) - 1) * 1.5 * 2 * 100
    else:
        a = count / (len(n) - 1) * 1.5 * 100
else:
    if int(n[len(n) - 1]) % 2 == 0:
        a = count / len(n) * 2 * 100
    else:
        a = count / len(n) * 100

print(f"{a:.2f}", end='%')
