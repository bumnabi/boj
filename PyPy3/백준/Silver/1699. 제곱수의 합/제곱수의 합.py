MAX=100001
dp=[MAX]*MAX
square=[]
for i in range(1,int(MAX**0.5)+1):
    dp[i*i]=1
    square.append(i*i)

for i in range(1, MAX):
    for j in square:
        if i+j >= MAX: break
        #print( f'{i}=,{dp[i]},j={dp[j]} i+j={dp[i+j]}')
        dp[i+j]=min(dp[i]+dp[j],dp[i+j])

print(dp[int(input())])