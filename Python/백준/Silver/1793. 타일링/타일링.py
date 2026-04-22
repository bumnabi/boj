dp=[1,1,3,5]

for i in range(4,251):
    dp.append(dp[-1]+dp[-2]+dp[-2])

while True:
    try:
        n=int(input())
        print( dp[n] )
    except:
        break