N,M=map(int,input().split())
l=[0]+list(map(int,input().split()))
ans=[-1]*N
for k in range(N):
    s=list(map(int,input().split()))
    for i in s:
        if l[i]:
            l[i]-=1
            ans[k]=i
            break
print(*ans)