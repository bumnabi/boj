#입력 
n=int(input())
arr=[0]+list(map(int,input().split()))

#dp 초기화
dp=[0]*(n+1)

#1부터 n까지의 dp를 구한다
for i in range(1,n+1):
    #합이 i가 되는 모든 조합중 최소값을 dp[i]에 저장
    temp=arr[i]
    for j in range(1,i//2+1):
        #print(f'{i}={j}+{i-j}')
        temp=min(dp[j] + dp[i-j],temp)
    dp[i]=temp

#n 값을 출력
print(dp[n])