N,M,K=map(int,input().split())
ans=0

while True:
    N-=2
    M-=1 
    if (N+M)<K or min(N,M) < 0: break 
    ans+=1

print(ans)