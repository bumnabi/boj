N=int(input())
L=list(map(int,input().split()))
dp=[[0]*21 for _ in range(N-1)]

dp[0][L[0]]=1
for i in range(1,N-1):
    for j in range(21):
        v=dp[i-1][j]
        if v==0: continue

        a,b=j+L[i],j-L[i]
        if 0<=a<=20: dp[i][a]+=v
        if 0<=b<=20: dp[i][b]+=v
print(dp[-1][L[-1]])