N,K=map(int,input().split())
arr=list(map(int,input().split()))

ans=-100000
for i in range(N-K+1):
    ans=max(ans,sum(arr[i:i+K]))
print(ans)