import sys
sys.setrecursionlimit(100000)
dx=[-1,1,0,0]
dy=[0,0,-1,1]
def DFS(i,j):
    data[i][j]=0
    for k in range(4):
        nx=i+dx[k]
        ny=j+dy[k]
        if 0<=nx<n and 0<=ny<m and data[nx][ny]==1:
            DFS(nx,ny)
    return

n,m=map(int,input().split())
data=[]
count=0
for i in range(n):
    x=input()
    p=[]
    for j in range(m):
        p.append(int(x[j]))
    data.append(p)

for i in range(n):
    for j in range(m):
        if data[i][j]==1:
            DFS(i,j)
            count+=1
print(count)