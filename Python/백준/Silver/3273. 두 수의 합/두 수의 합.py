N=int(input())
arr=list(map(int,input().split()))
arr.sort()
x=int(input())

l,r=0,N-1
ans=0
while l<r:
    sum=arr[l]+arr[r]
    if sum==x:
        ans+=1
        r-=1
        l+=1
    elif sum<x:
        l+=1
    else:
        r-=1

print(ans)