N,M=map(int,input().split())
good=[ [True]*(N+1) for _ in range(N+1)]

for _ in range(M):
    a,b=map(int,input().split())
    good[a][b]=good[b][a]=False 

ans=0
for i in range(1,N+1):
    for j in range(i+1,N+1):
        for k in range(j+1,N+1):
            if good[i][j] and good[i][k] and good[j][k]:
                ans+=1

print(ans)