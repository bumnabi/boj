N,K,B=map(int,input().split())
light=[0]*N
for _ in range(B):
    light[int(input())-1]=1
window=sum(light[:K])
ans=window
for i in range(K,N):
    window=window+light[i]-light[i-K]
    ans=min(window,ans)
print(ans)