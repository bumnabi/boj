import math
from itertools import combinations 

l=list(map(int,input().split()))
ans=10000000

# 모든 3자리 조합을 구한다.
for a in combinations(l,3):
    # 각 조합의 최소 공배수 중 
    # 가장 작은 값을 ans로 구한다.
    s=math.lcm(*a)
    if ans > s: ans = s

print(ans)