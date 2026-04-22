N=int(input())
l=list(map(int,input().split()))
l2=[[] for _ in range(N+1)]

for i,v in  enumerate(l):
    l2[v].append(i)

ans=0
for (a,b) in l2[1:]:
    ans=max(ans,b-a-1)
print(ans)