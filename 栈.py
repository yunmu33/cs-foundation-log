class node:
    def __init__(self,data):
        self.data = data
        self.next = None

class Stack:
    def __init__(self):
        self.st = node(0)
    def push(self, x):
        a=node(x)
        a.next=self.st.next
        self.st.next=a
    def pop(self):
        if(self.st.next!=None):
            self.st.next=self.st.next.next
    def peek(self):
        return self.st.next.data
    def is_empty(self):
        if self.st.next == None:
            return True
        else:
            return False

s=list(input())
st=Stack()
flag=0
for i in s:
   if(i=='(' or i=='[' or i=='{'):
       st.push(i)
   else:
       if(st.is_empty()):
           flag=1
           break
       elif(i==')' and st.peek()!='('):
           flag=1
           break
       elif(i==']' and st.peek()!='['):
           flag=1
           break
       elif(i=='}' and st.peek()!='{'):
           flag=1
           break
       else:
           st.pop()

if(st.is_empty()==False):
    print('NO')
else:
    if(flag==1):
       print('NO')
    else:
        print('YES')



