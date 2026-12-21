n,m=map(int,input().split())
ex,ey=0,0
sx,sy=0,0
data=[]
for i in range(n):
    a=input()
    x=[]
    for j in range(m):
        x.append(a[j])
        if a[j]=='S':
            sx=i
            sy=j
        if a[j]=='E':
            ex=i
            ey=j
    data.append(x)

dx=[1,-1,0,0]
dy=[0,0,1,-1]

dist=[[-1]*m for _ in range(n)]
dist[sx][sy]=0
q=[(sx,sy)]
head=0
while head<len(q):
    x,y=q[head]
    head+=1
    for i in range(4):
        nx,ny=x+dx[i],y+dy[i]
        if 0 <= nx < n and 0 <= ny < m and data[nx][ny] != '#' and dist[nx][ny] == -1:
            dist[nx][ny] = dist[x][y] + 1
            q.append((nx,ny))
print(dist[ex][ey])