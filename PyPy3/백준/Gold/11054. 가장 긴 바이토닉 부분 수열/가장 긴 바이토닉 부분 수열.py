N=int(input())
arr=list(map(int,input().split()))

#연속해서 증가되는 길이
dp_inc=[0]*N
#연속해서 감소되는 길이
dp_dec=[0]*N

#모든 값에 대해서 
for i in range(N): 
    #i까지 arr[i] 보다 작은값들중 가장 큰 dp 값을 구한다
    max_prev_inc=0
    for j in range(i):
        if arr[j]<arr[i]:
            max_prev_inc=max(max_prev_inc,dp_inc[j])

    dp_inc[i]=max(max_prev_inc+1,dp_inc[i])

    max_prev_dp=0
    #연속해서 감소되는 구간의 길이를 구하기 위해서 
    # dp_dec 는 뒤에서부터 검사해온다 reverse_i를 구하여 
    # 끝에서부터 증가되는 dp 값을 구한다. 
    r_i=-i-1
    for j in range(-1,r_i,-1):
        if arr[j]<arr[r_i]:
            max_prev_dp=max(max_prev_dp,dp_dec[j])
    dp_dec[r_i]=max_prev_dp+1

ans=-1
for i in range(N):
    ans=max(ans, dp_inc[i] + dp_dec[i] - 1)
print(ans)