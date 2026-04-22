def Fibonacci(n):
    if n==1: return 1
    if n==0: return 0

    return Fibonacci(n-1)+Fibonacci(n-2)

N=int(input())
print(Fibonacci(N))