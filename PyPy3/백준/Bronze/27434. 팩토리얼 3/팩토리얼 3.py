#27434 팩토리얼 3
import sys
sys.setrecursionlimit(10**6)

def fac(n):
    if n<=1: return 1
    return n*fac(n-1)

n=int(input())
print(fac(n))