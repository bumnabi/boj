N=123456*2
fib=[True]*(N+1)
fib[0],fib[1]=False,False

for i in range(2,int(N**0.5)+1):
    if not fib[i]: continue
    for j in range(i*2,N+1,i):
        fib[j]=False

def check(s,e):
    rtn=0
    for i in range(s,e+1):
        if fib[i]: rtn+=1

    return rtn 

while True:
    n=int(input())
    if n==0: break 
    print(check(n+1,2*n))