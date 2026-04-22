MAX=10000
V=[True]*(MAX+1)
V[0:2]=[0,0]
for i in range(2,int(MAX**0.5)+1):
    if not V[i]: continue
    for j in range(i*i,MAX+1,i):
        V[j]=0

T=int(input())
for _ in range(T):
    n=int(input())
    for i in range(n//2, 1,-1):
        if V[i] and V[n-i]: break
    print(i,n-i)