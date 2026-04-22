#input
mii=lambda:map(int,input().split())
N,M=mii()
r=list(mii())
c=list(mii())

#init var
max_c=sum(c)
dp=[0]*(max_c+1)

ans=float('inf')

#dp[j] : j cost로 얻을 수 있는 최대 RAM
for i in range(N):
    for j in range(max_c,-1,-1):
        if j>=c[i]:
            dp[j]=max(dp[j-c[i]] + r[i], dp[j])

        if dp[j]>=M:
            ans=min(ans,j)
#answer
print(ans)