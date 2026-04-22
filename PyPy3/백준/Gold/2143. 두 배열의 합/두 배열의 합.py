from itertools import combinations
from bisect import bisect_left as bl,bisect_right as br

def subarr(l,n):
    rtn=[]
    for length in range(1,n+1):
        for j in range(n):
            if j+length<=n:
                rtn.append(sum(l[j:j+length]))
    rtn.sort()
    return rtn
#input
T=int(input())
N=int(input())
l1=list(map(int,input().split()))
M=int(input())
l2=list(map(int,input().split()))

#l1과 l2의 sub array를 구한다
A=subarr(l1,N)
B=subarr(l2,M)

#binary search로 B에서 A+B=T를 만족하는 조합의 개수를 구하고 누적한다
ans=0
for i in A:
    ans+=(br(B,T-i) - bl(B,T-i))
print(ans)