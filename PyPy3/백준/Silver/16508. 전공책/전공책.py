from itertools import combinations
T=list(input())
N=int(input())
l=[]
for _ in range(N):
    c,t=input().split()
    l.append( [int(c), list(t)])

ans=10**10
num=list(range(N))
for i in range(1,N+1):
    for j in combinations(num,i):
        temp=[]
        cost=0
        for k in j:
            cost+=l[k][0]
            temp.extend(l[k][1])
        
        for i in T:
            if i in temp:
                temp.remove(i)
            else:
                break
        else:
            ans=min(ans,cost)

print(-1 if ans==10**10 else ans)