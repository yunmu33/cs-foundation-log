n=int(input())
f=[]
l=[]
for i in range(n):
    x,y=input().split()
    if i<n//2:
        f.append([x,y])
    else:
        l.append([x,y])

a=n//2-1
for i in range(n//2):
    if f[i][0]=='0':
        for j in range(n//2):
            if l[a-j][0]=='1':
                print(f[i][1],l[a-j][1])
                l[a-j][0]='-1'
                break
    else:
        for j in range(n//2):
            if l[a-j][0]=='0':
                print(f[i][1],l[a-j][1])
                l[a-j][0]='-1'
                break
