#입력 및 변수 초기화 
n=int(input())
arr=list(map(int,input().split()))
dp=[1]*n

#모든 i값을 처음부터 자기 앞까지 검사를 하여 
#i번째 dp값을 갱신한다. 
for i in range(1,n):
    for j in range(i):
        #j값이 i값보다 작고, dp 갱신이 필요하면 갱신
        if arr[j]<arr[i]:
            dp[i]=max(dp[i],dp[j]+1)

target=max(dp)
print(target)

#결과 값 출력 : 끝에서부터 target 값을 찾는다
ans=[]
for i in range(len(dp)-1,-1,-1):
    if dp[i]==target:
        ans.append(arr[i])
        target-=1
print(*ans[::-1])