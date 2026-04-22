#2156 포도주 시식, 실버1
#점화식으로 구현
n=int(input())
wine=[int(input()) for _ in range(n)]

dp = [0]*(n)

#주요 알고리즘 : wine을 한잔씩 추가하며 구할 수 있는 최대값을 dp에 계산

#앞 3개 값은 단순 계산으로 값을 구한다.
dp[0] = wine[0]
if n>=2: dp[1] = wine[0]+wine[1]
#wine[2]이 0일수도 있기때문에 dp[1]을 포함하여 최대값을 구한다.
if n>=3: dp[2] = max(dp[1],wine[1]+wine[2],wine[0]+wine[2])

for i in range(3,n):
    #현재 wine이 0이라 이전 최대값을 승계하는 경우
    case1 = dp[i-1]
    #-2번째에 현재 와인을 포함 하는 경우
    case2 = dp[i-2] + wine[i] 
    #-3번째에 직전와인 및 현재 와인 두잔을 포함하는 경우
    case3 = dp[i-3] + wine[i-1] + wine[i]
    #case1~3 중 최대값을 dp[i] 저장
    dp[i]=max(case1,case2,case3)

#print(dp)
print(dp[n-1])