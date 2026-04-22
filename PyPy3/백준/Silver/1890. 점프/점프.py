N=int(input())
arr=[list(map(int,input().split())) for _ in range(N)]
dp=[[0]*N for _ in range(N)]

dp[0][0]=1
for y in range(N):
    for x in range(N):
        d=arr[y][x]
        for (ny,nx) in [(y+d,x),(y,x+d)]:
            if 0<=ny<N and 0<=nx<N and (y,x)!=(ny,nx):
                dp[ny][nx]+=dp[y][x]

print(dp[-1][-1])