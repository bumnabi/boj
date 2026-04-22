prev=[1]*10
dp=[0]*1001
dp[1]=10

for i in range(2,1001):
    last=dp[i-1]
    temp=last
    current=[last]
    for j in range(9):
        last=last-prev[j]
        temp+=last
        current.append(last)
    prev=current
    dp[i]=temp

n=int(input())
print(dp[n]%10007)