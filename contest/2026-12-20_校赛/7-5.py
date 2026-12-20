n = int(input())
str = input()
flag = 1
left = 0
right = len(str) - 1
while left < right:
    if (str[left] != str[right]):
        flag = 0
    left += 1
    right -= 1

if flag == 1:
    print("YES")
else:
    print("NO")
