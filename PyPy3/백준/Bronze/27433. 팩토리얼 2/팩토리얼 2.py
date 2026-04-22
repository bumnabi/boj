#27433 팩토리얼2
def fac(n):
    if n<=1: return 1
    return n*fac(n-1)

n=int(input())
print(fac(n))