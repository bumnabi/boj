def check(a):
    cnt=a.count(-1)
    if cnt==2 and a[0]!=-1:
        return 1
    elif cnt==1 and a[2]==-1:
        if a[0]<=a[1]:
            return 1
    elif cnt==0:
        if a[0]<=a[1] and a[1]<=a[2]:
            return 1 
    
    return 0

ans=0
for _ in range(int(input())):
    a=list(map(int,input().split()))
    ans+=check(a)

print(ans)