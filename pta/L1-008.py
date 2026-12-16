a,b=map(int,input().split())
sum=0
count=0
for i in range(a,b+1):
    print(f"{i:5d}",end='')
    count+=1
    if(count==5):
        count=0
        print()
    sum+=i
if(count!=0):
    print()
print("Sum =",sum)
