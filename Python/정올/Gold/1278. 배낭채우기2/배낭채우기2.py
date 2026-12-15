N,W=map(int,input().split())
jewel=[tuple(map(int,input().split())) for _ in range(N)]
# print(jewel)

dp=[0]*(W+1)
#0-1 배낭 문제이기 때문에 무게가 감소하는 방향으로 담을지 말지를 판단한다.
for w,p in jewel:
    for j in range(W,0,-1):
        if j-w>=0:
            dp[j]=max(dp[j-w]+p,dp[j])
print(dp[W])