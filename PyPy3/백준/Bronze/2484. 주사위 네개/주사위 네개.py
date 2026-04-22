def check(n,c):
    # print(arr,c)
    if n==4 and max(c)==4:
        #print('-',c.index(4),c[c.index(4)])
        v=50000+c.index(4)*5000
        return (True,v) 
    elif n==3 and max(c)==3:
        v=10000+c.index(3)*1000
        return (True,v) 
    elif n==2 and c.count(2)==2:
        i1=c.index(2,0)
        i2=c.index(2,i1+1)
        v=2000+i1*500+i2*500
        return (True, v)
    elif n==2 and c.count(2)==1: 
        i1=c.index(2,0)
        v=1000+i1*100
        return (True, v)
    elif n==1:
        v=max(arr)*100
        return (True,v)

    return (False,0) 

ans=0
n=int(input())
for _ in range(n):
    arr=list(map(int,input().split()))
    count=[0]*7

    for i in arr:
        count[i]+=1 
    
    for i in range(4,0,-1):
        rtn=check(i,count)
        if rtn[0]==True:
            ans=max(ans, rtn[1])
            #print(ans,rtn[1],arr,'>>',i)
            break 

print(ans)