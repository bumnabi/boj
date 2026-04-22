N,K=map(int,input().split())
l=[tuple(map(int,input().split())) for _ in range(N)]
ans=[0]*N
for i in range(K):
    m,c,candidate=0,0,0
    for j in range(N):
        if m<l[j][i]:
            c=1
            m=l[j][i]
            candidate=j
        elif m==l[j][i]:
            c+=1
    if c==1:
        ans[candidate]=1

print(sum(ans))