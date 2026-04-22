def fn(n):
    for i in range(44,-1,-1):
        x=2**i
        if n>x:
            return x
        
    return 0


n=int(input())

ans=0
while n!=0:
    n=fn(n)
    ans+=1

print(ans)