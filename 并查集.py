n,m=map(int,input().split())
p=[i for i in range(0,n+1)]
count=n

def find(x):
    if x==p[x]:
        return x
    else:
        p[x]=find(p[x])
        return p[x]

def union(x,y):
    rootx=find(x)
    rooty=find(y)
    if rootx!=rooty:
        p[rootx]=rooty
        return True
    else:
        return False

for _ in range(m):
    a,b=map(int,input().split())
    if union(a,b):
        count-=1

print(count)