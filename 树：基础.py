class node:
    def __init__(self,data):
        self.data=data
        self.right=None
        self.left=None


def build(str):
    global i
    ch=str[i]
    i+=1
    if ch=='#' :
        return None
    root=node(ch)
    root.left=build(str)
    root.right=build(str)
    return root


def first(root):
    if(root==None):
        return
    print(root.data,end="")
    first(root.left)
    first(root.right)
def medium(root):
    if(root==None):
        return
    medium(root.left)
    print(root.data,end="")
    medium(root.right)
def last(root):
    if(root==None):
        return
    last(root.left)
    last(root.right)
    print(root.data,end="")

i=0
str=input()
root=build(str)
first(root)
print()
medium(root)
print()
last(root)