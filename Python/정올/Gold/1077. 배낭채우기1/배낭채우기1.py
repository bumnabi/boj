N,W=map(int,input().split())
jewel=[tuple(map(int,input().split())) for _ in range(N)]
# print(jewel)

dp=[0]*(W+1)
#완전배낭 문제이기 때문에 계속 추가로 물건을 담을 수 있다.
#그래서 무게가 증가하는 방향으로 p가치를 더 담는게 유리할지, 아닐지 판단
for w,p in jewel:
    for j in range(W+1):
        if j-w>=0:
            dp[j]=max(dp[j-w]+p,dp[j])
print(dp[W])