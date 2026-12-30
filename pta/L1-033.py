y,n=map(int,input().split())
count=0
while True:
    s=set()
    a=y//1000
    b=(y-a*1000)//100
    c=(y-a*1000-b*100)//10
    d=y%10
    s.add(a)
    s.add(b)
    s.add(c)
    s.add(d)
    if len(s)==n:
        break
    else:
        count+=1
        y+=1

print(count,f"{y:04d}")
