MAX=10_000_001
dp=[0]*MAX
dp[1]=5
dp[2]=4*5

for i in range(3,MAX):
    dp[i]=(dp[i-1]*5)%1000_000_007

for _ in range(int(input())):
    print( dp[int(input())] )