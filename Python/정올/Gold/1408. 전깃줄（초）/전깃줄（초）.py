N=int(input())
arr = [tuple(map(int,input().split())) for _ in range(N)]

arr.sort()
# i번째 전선의 lis 개수를 카운트
# i번째 전선보다 A번호도 작고,B번호 작은 전선 중 가장 큰 dp값 + 1 (like LIS)
dp=[1]*N
for i in range(N):
    for j in range(i):
        if arr[i][0]>arr[j][0] and arr[i][1]>arr[j][1]:
            dp[i]=max(dp[i],dp[j]+1)
# print(dp)
#전체 개수 - 최대값 = 제거할 전선수
print(N-max(dp))