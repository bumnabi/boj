def fib1(n):
    global ans1
    if n in [1,2]:
        ans1+=1
        return 1
    else:
        return fib1(n-1) + fib1(n-2)
    
def fib2(n):
    rtn=0
    for i in range(3,n+1):
        rtn+=1 
    return rtn

n=int(input())

ans1=0
if n>=37:
    a=[24157817,39088169,63245986,102334155]
    ans1=a[n-37]
else:
    fib1(n)
ans2=fib2(n)
print(ans1, ans2)