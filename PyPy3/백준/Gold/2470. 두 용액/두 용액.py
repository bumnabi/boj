N=int(input())
arr=list(map(int,input().split()))
arr.sort()

min=10**10
ans=()

l,r=0,N-1
while l<r:
    t=arr[l]+arr[r]

    if min>abs(t):
        min=abs(t)
        ans=(arr[l],arr[r])
    
    if t==0:
        break
    elif t>0:
        r-=1
    else:
        l+=1
    
print(*ans)