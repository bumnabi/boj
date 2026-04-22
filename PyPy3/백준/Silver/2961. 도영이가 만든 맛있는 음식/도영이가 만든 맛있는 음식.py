from itertools import combinations
N=int(input())
l=[list(map(int,input().split())) for _ in range(N)]

nums=list(range(N))
ans=10**9
for i in range(1, N+1):
    for c in combinations(nums,i):
        S,B=1,0
        for j in c:
            S*=l[j][0]
            B+=l[j][1]
        ans=min(ans,abs(S-B))
print(ans)