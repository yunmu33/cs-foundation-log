qz = [7, 9, 10, 5, 8, 4, 2, 1, 6, 3, 7, 9, 10, 5, 8, 4, 2]
M = ['1', '0', 'X', '9', '8', '7', '6', '5', '4', '3', '2']
n = int(input())
flag = 1
for i in range(n):
    s = input()
    count = 0
    for j in range(17):
        if 'A' <= s[j] <= 'z':
            flag = 0
            print(s)
            break
        a = int(s[j])
        count += a * qz[j]
    if M[count % 11] != s[17] and j == 16:
        print(s)
        flag = 0
if flag == 1:
    print("All passed")
