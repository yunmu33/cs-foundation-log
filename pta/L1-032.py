a=input().split()
n=int(a[0])
c=a[1]
data=input()

if len(data)<n:
    print(c*(n-len(data))+data)
else:
    d=len(data)-n
    print(data[d:])
