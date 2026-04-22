N,M=map(int,input().split())
T=list(map(int,input().split()))
win=sum(T[:M])
ans=win
for i in range(M,N):
    win=win+T[i]-T[i-M]
    ans=max(win,ans)
print(ans)