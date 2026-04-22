from itertools import combinations
N,L,R,X=map(int,input().split())
l=list(map(int,input().split()))
l.sort()

ans=0
for i in range(1,N+1):
    for j in combinations(l,i):
        s=sum(j)
        if L<=s<=R and (j[-1]-j[0])>=X:
            ans+=1

print(ans)