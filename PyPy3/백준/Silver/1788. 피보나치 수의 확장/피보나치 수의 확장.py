n=int(input())

if n>=0:
    if n<=1:
        fib=[0,1]
        ans=fib[n]
    else:
        a,b=0,1
        for i in range(2,n+1):
            c=(a+b)%1000000000
            a,b=b,c
        ans=c
else:
    if n>=-2:
        fib=[-1,1]
        ans=fib[n]
    else:
        a,b=1,-1
        for i in range(-3,n-1,-1):
            c=a-b
            if c>=0:
                c%=1000000000
            else:
                c=-(-c%1000000000)
            a,b=b,c
        ans=c

print(1 if ans>0 else 0 if ans==0 else -1)
print(abs(ans))