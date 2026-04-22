MAX=91
dp=[0]*MAX

cnt=[ [0,0] for _ in range(MAX)]
cnt[1]=[0,1]
dp[1]=1

for n in range(2,MAX):
    cnt[n][0] = cnt[n-1][0] + cnt[n-1][1]
    cnt[n][1] = cnt[n-1][0]
    dp[n] = sum(cnt[n])

print(dp[int(input())])