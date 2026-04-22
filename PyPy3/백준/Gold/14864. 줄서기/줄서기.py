
N,M=map(int,input().split())

l=list(range(N+1))
v=[0]*(N+1)

for _ in range(M):
    a,b=map(int,input().split())
    l[a]+=1
    l[b]-=1

for i in range(1,N+1):
    if 1<=l[i]<=N and not v[l[i]]:
        v[l[i]]=1
    else:
        print(-1)
        break
else:
    print(*l[1:])