#11050 이항계수, 브론즈1
fac = [1]*11 

for i in range(2,11):
    fac[i]=i*fac[i-1]

n,k  = map(int,input().split())
ans = fac[n] / (fac[n-k]*fac[k])
print(int(ans))