import sys

input=sys.stdin.readline
H,W=map(int,input().split())
arr=[input() for _ in range(H)]
dp=[[0] *W for _ in range(H)]

# 3개 좌표 값을 보고 dp를 채운다
# 예시
# a a
# a b :  b좌표 값이 1일때 dp값은 3개 a 좌표의 최소값 + 1

# a값들이 (그냥 한줄표 표현)
#  0 1 1 과 같이 0이 끼어 있으면 1 
#  1 1 1 이라면 2 
#  3 2 2 이라면 3

ans=0
for y in range(H):
    for x in range(W):
        if arr[y][x]=='0': continue
        #첫번째 행,열은 1로 채운다.
        if y==0 or x==0:
            dp[y][x]=1
        else: # min(3개 좌표 dp값) + 1
            dp[y][x]=min(dp[y-1][x-1],dp[y-1][x],dp[y][x-1])+1
        ans=max(dp[y][x],ans)
print(ans*ans)