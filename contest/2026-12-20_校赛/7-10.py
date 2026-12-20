n = int(input())
str = input()
s = []
flag = 1
top = -1
for i in range(n):
    if str[i] == '(' or str[i] == '[' or str[i] == '{':
        s.append(str[i])
        top += 1
    elif str[i] == ')' and str[top] != '(':
        flag = 0
        break
    elif str[i] == ']' and str[top] != '[':
        flag = 0
        break
    elif str[i] == '}' and str[top] != '{':
        flag = 0
        break
    else:
        if top != -1:
            s.pop(-1)
            top -= 1

if top != -1:
    print("非法")
else:
    if flag == 1:
        print("合法")
    else:
        print("非法")
