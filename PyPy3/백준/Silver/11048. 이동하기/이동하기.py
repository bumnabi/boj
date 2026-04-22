H,W=map(int,input().split())
arr=[list(map(int,input().split())) for _ in range(H)]

dp = [ [0]*W for _ in range(H)]
dp[0][0]=arr[0][0]
for y in range(H):
    for x in range(W):
        if x==0 and y==0: continue
        if x==0 and y>=1:
            dp[y][x]=dp[y-1][x]+arr[y][x]
        elif y==0 and x>=1:
            dp[y][x]=dp[y][x-1]+arr[y][x]
        else:
            dp[y][x]=max(dp[y-1][x],dp[y][x-1])+arr[y][x]
print(dp[-1][-1])