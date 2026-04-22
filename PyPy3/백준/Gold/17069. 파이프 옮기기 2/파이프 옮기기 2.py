N=int(input())
arr=[list(map(int,input().split())) for _ in range(N)]
dp=[[[0,0,0] for _ in range(N)] for _ in range(N)]
dp[0][1][1]=1

for y in range(N):
  for x in range(2,N):
    if arr[y][x]==1: continue
    dp[y][x][1]=dp[y][x-1][1]
    if x-1>=0: dp[y][x][1]+=dp[y][x-1][0]

    dp[y][x][2]=dp[y-1][x][0]+dp[y-1][x][2]
    if y>0 and arr[y-1][x]==arr[y][x-1]==0: 
      dp[y][x][0]=sum(dp[y-1][x-1])

print(sum(dp[-1][-1]))