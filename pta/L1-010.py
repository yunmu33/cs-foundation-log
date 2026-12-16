a=list(map(int,input().split()))
a.sort()
flag=1
for i in a:
    if(flag==1):
        print(i,end='')
        flag=0
    else:
        print("->"+str(i),end='')
