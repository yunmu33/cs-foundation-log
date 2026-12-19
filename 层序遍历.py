class node:
    def __init__(self,data):
        self.data = data
        self.right = None
        self.left = None

i=0
def build(str):
    global i
    ch=str[i]
    i+=1
    if ch=='#':
        return None
    root = node(ch)
    root.left=build(str)
    root.right=build(str)
    return root


str=input()
root=build(str)
if root==None:
    print()
else:
    a=[root]
    p=0
    f=0
    while p<len(a):
        size=len(a)
        for i in range(f,size):
            x=a[p]
            p+=1
            if i==f:
                print(x.data,end='')
            else:
                print(' '+x.data,end='')

            if x.left:
                a.append(x.left)
            if x.right:
                a.append(x.right)
        f=size
        print()