H,W=map(int,input().split())

ans=0
min1=10**9
for i in range(H):
    l=list(map(int,input().split()))
    min1=min(min(l),min1)
    ans+=sum(l)
print(ans-min1)