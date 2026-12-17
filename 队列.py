class node:
    def __init__(self,data):
        self.data = data
        self.next = None

class queue:
    def __init__(self):
        self.qu=node(0)
        self.tail=self.qu

    def enqueue(self,data):
        new=node(data)
        self.tail.next=new
        self.tail=new

    def dequeue(self):
        if(self.qu.next!=None):
            p=self.qu.next
            self.qu.next=self.qu.next.next
            if(self.qu.next==None):
                self.tail=self.qu
            return p
        else:
            return None

    def front(self):
        if(self.qu.next!=None):
            return self.qu.next.data
        else:
            return None

    def is_empty(self):
        return self.qu.next==None


n,k=map(int,input().split())
q=queue()
for i in range(1,n+1):
    q.enqueue(i)

a=q.qu.next
while(a.next!=None):
    a=a.next
a.next=q.qu.next

f=q.qu
flag=1
for i in range(0,n):
    for j in range(0,k-1):
        f=f.next
    if(flag==1):
        print(f.next.data,end='')
        flag=0
    else:
        print(" "+str(f.next.data),end='')
    f.next=f.next.next



