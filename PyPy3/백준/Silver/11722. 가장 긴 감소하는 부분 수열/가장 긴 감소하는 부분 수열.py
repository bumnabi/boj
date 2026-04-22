N=int(input())
arr=list(map(int,input().split()))

dp=[0]*N

#모든 값에 대해서 
for i in range(N):
    max_prev_dp=0
    # i까지 값중 자기보다 큰값이면서 가장 큰 dp 값을 구한다
    for j in range(i):
        if arr[j]>arr[i]:
            max_prev_dp=max(max_prev_dp,dp[j])
    #max_prev_dp에 자신의 길이를 누적
    dp[i]=max_prev_dp+1

print(max(dp))