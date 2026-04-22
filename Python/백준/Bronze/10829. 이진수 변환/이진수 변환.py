def sol(n):
    if n<2:
        return str(n)
    
    ret = n%2
    return sol(n//2) + str(ret)

N=int(input())
print(sol(N))