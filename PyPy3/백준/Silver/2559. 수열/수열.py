#2559 수열
n,k = map(int,input().split())
nums = list(map(int,input().split()))

# sum_k : k개 온도의 임시 합
sum_k=sum(nums[:k])
# answer : sum_k중 가장 큰 값
answer=sum_k

#모든 경우의 수를 대상으로 최대값을 구하다.
for i in range(k,n):
    #i로 부터 k개의 합 (k구간 앞쪽 항목을 빼고,i번째 항목을 더한다)
    sum_k=sum_k-nums[i-k]+nums[i]
    #print(answer,nums[i-k],nums[i],sum_k)
    answer = max(answer,sum_k)
print(answer)
