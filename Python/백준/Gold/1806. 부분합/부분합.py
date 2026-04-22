N,S=map(int,input().split())
arr=list(map(int,input().split()))

ans=10**8
l,r=0,0
sum=arr[0]
while True:
    if sum>=S:
        ans=min(ans,r-l+1)
        sum-=arr[l]
        l+=1
    else:
        r+=1
        if r==N: break
        sum+=arr[r]

print(ans if ans!=10**8 else 0)