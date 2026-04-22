fib=[0,1]

n=int(input())
for i in range(n-1):
    fib.append(fib[-2]+fib[-1])
print(fib[n])