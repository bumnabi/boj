import sys
input=sys.stdin.readline
print=sys.stdout.write

while True:
    N,M=input().split()
    N,M=int(N),int(float(M)*100.0+0.5)
    if N+M==0: break

    dp=[0]*(M+1)
    for i in range(N):
        cal,p=input().split()
        cal,price=int(cal),int(float(p)*100.0+0.5)
        for w in range(price,M+1):
            nc=dp[w-price] + cal
            if dp[w]<nc:
                dp[w] = nc

    print(f'{dp[-1]}\n')