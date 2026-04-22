N=int(input())
arr=list(map(int,input().split()))

dp=[0]*N

#모든 값에 대해서 
for i in range(N):
    max_prev_dp=0
    #자신의 앞쪽 값 중 자기보다 작은면서 가장 큰 dp 값을 구한다
    for j in range(i):
        if arr[j]<arr[i]:
            max_prev_dp=max(max_prev_dp,dp[j])
    #max_prev_dp에 자신의 값을 누적한다
    dp[i]=max_prev_dp+arr[i]

print(max(dp))