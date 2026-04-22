import sys 
input=sys.stdin.readline
print=sys.stdout.write

def dp_update(n):
  dp[0:2]=0,1
  prefix_sum=1

  for i in range(2,n+1):
      for j in range(i,n+1,i):
        dp[j]+=i
      prefix_sum+=dp[i]
      dp[i]=prefix_sum

dp=[1]*1_000_001
dp_update(1_000_000)

for _ in range(int(input())):
  print(str(dp[int(input())])+'\n')