N,K=input().split()
N=int(N)

ans=0
for h in range(0,N+1):
    for m in range(0,60):
        for s in range(0,60):
            time=f'{h:02}{m:02}{s:02}'
            if K in time: ans+=1 
print(ans)