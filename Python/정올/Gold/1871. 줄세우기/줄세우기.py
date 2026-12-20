import sys
from bisect import bisect_right as br
input=sys.stdin.readline

#입력
N=int(input())
arr=[int(input()) for _ in range(N)]
dp=[0]*N
for i in range(N):
    dp[i]=1

    # i 앞쪽 항목들 중에 arr[i]보다 작은 항목들 중에서 
    # dp[j]가 가장 큰 값을 찾아서 dp[i]에 더해준다.
    # i번째 항목을 포함하는 가장 긴 증가하는 부분 수열의 길이를 구하는 과정
    m=0
    for j in range(i):
        if arr[i]>arr[j]:
            if m<dp[j]:
                m=dp[j]
    dp[i]+=m

#옮겨야 하는 항목의 최소 개수 = 전체 항목 수 - 가장 긴 증가하는 부분 수열의 길이
print(N-max(dp))