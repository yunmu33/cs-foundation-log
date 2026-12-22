n,m=map(int,input().split())
class Node:
    def __init__(self,data):
        self.data=data
        self.next=None

l=[Node(0) for i in range(n+1)]
for i in range(m):
    x,y=map(int,input().split())
    a=Node(x)
    b=Node(y)
    b.next=l[x].next
    l[x].next=b
    a.next=l[y].next
    l[y].next=a

count=0
visit=[0]*(n+1)
visit[0]=1
d=[]
head=0
for i in range(1, n+1):
    if visit[i]==0:
        d.append(i)
        visit[i]=1
        while head<len(d):
            e=l[d[head]].next
            while e!=None:
                if visit[e.data]==0:
                    visit[e.data]=1
                    d.append(e.data)
                e=e.next
            head+=1
        count+=1
print(count)