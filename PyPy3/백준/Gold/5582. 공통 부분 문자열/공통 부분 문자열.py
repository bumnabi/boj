# 2차원 dp로 풀이
# y는 세로방향,x는 가로방향
# 가로 방향으로 탐색하며 같은게 있으면 좌상단 값에 + 1
#  (이전 글씨의 카운트 결과값 == 좌상단)
sy=input()
sx=input()

dp=[[0]*len(sx) for _ in range(len(sy))]
ans=0
for y in range(len(sy)):
    for x in range(len(sx)):
        if sy[y]==sx[x]:
            py,px=y-1,x-1
            if py<0 or px<0: #테두리이면 1
                dp[y][x]=1
            else:
                dp[y][x]=dp[py][px]+1
    ans=max(max(dp[y]),ans)

print(ans)