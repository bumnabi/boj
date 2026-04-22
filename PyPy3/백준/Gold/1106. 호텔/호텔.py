C,N=map(int,input().split())
city=[tuple(map(int,input().split())) for _ in range(N)]
INF=float('inf')
#가로축은 고객 수, 세로방향은 도시 수
dp=[[INF]*1100 for _ in range(N+1)]
dp[0][0]=0

ans=INF
#dp[i][j] : i개 도시를 홍보해서 j 고객수를 얻기 위한 최소 비용
for i,(cost,cstm) in enumerate(city):
    for j in range(1100):
        if j-cstm >=0:
          dp[i+1][j]=min(dp[i+1][j-cstm]+cost,dp[i][j])
        else:
          dp[i+1][j]=dp[i][j]
        #유치하는 고객수(j)가 C보다 크거나 같으면서 ans보다 작으면 저장
        if C<=j and ans > dp[i+1][j]:
          ans=dp[i+1][j]

print(ans)