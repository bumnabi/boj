from itertools import combinations
from bisect import bisect_left as bl,bisect_right as br

def find(l,target):
    return br(l,target)-bl(l,target)

def makecomb(l,grp):
    for i in range(1,len(l)+1):
        for j in combinations(l,i):
            grp.append(sum(j))
    grp.sort()

#input
N,S=map(int,input().split())
nums=list(map(int,input().split()))

#절반식 나누어 모든 조합의 합을 저장
A,B=[],[]
makecomb(nums[:N//2],A)
makecomb(nums[N//2:],B)

# 합이 s가 되는 A+B 경우의 수를 구한다.
ans=0
for i in A:
    ans+=find(B,S-i)
#각 그룹 A,B내에 포함된 S의 개수를 누적
ans+=find(A,S)
ans+=find(B,S)

print(ans)