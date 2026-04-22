#10만개의 dictionary를 선언하고 각 숫자로 끝나는 조합의 갯수를 저장
MAX=100001
dp=[ {1:0,2:0,3:0} for _ in range(MAX)]

#1,2,3에 대한 dictionary 초기화 
dp[1][1]=1
dp[2][2]=1
dp[3] = {1:1,2:1,3:1}

for i in range(4,MAX): #숫자 i
    dp[i][1] = (dp[i-1][2]+dp[i-1][3]) % 1000000009
    dp[i][2] = (dp[i-2][1]+dp[i-2][3]) % 1000000009
    dp[i][3] = (dp[i-3][1]+dp[i-3][2]) % 1000000009

#입력값에 대한 dictionary 값의  합을 구하고 출력
for _ in range(int(input())):
    n=int(input())
    print(sum(dp[n].values())% 1000000009)