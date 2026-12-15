class node:
    def __init__(self,data):
        self.data = data
        self.next = None

n=int(input())
head=node(0)
for i in range(n):
    a=input().split()
    c=a[0]
    if len(a)>1:
        data=int(a[1])
    if c=='H':
        a=node(data)
        a.next=head.next
        head.next=a
    elif c=='T':
        p=head
        while(p.next!=None):
            p=p.next
        x=node(data)
        p.next=x
    elif c=='D':
        p=head
        while(p!=None):
            if(p.next!=None and p.next.data==data):
                p.next=p.next.next
                break;
            p=p.next
    elif c=="P":
        p=head.next
        if(p==None):
            print("EMPTY")
        else:
            flag=1
            while(p!=None):
                if(flag==1):
                    print(p.data,end='')
                    flag=0
                else:
                    print(" "+str(p.data),end='')
                p=p.next
            print()