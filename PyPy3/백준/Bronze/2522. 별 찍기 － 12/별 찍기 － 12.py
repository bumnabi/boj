def f(R):
 for i in R:print(f'{"*"*i:>{n}}')
n=int(input())
f(range(1,n+1))
f(range(n-1,0,-1))