n=int(input())
ans=0
for i in range(n):
    a,b,c=map(int,input().split())
    tmp=0
    if a==b==c:
        tmp=10000+b*1000
    elif a==b or b==c:
        tmp=1000+b*100 
    elif a==c:
        tmp=1000+a*100
    else:
        tmp=max(a,b,c)*100
    ans=max(ans,tmp)
print(ans)