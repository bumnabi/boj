from collections import Counter
import sys
input=sys.stdin.readline
N=int(input())
l=[int(input()) for _ in range(N)]
c=Counter(l)
ans_v=-10**12
ans_k=10**12
for k,v in c.items():
    if ans_v<v:
        ans_k,ans_v=k,v
    elif ans_v==v and ans_k>k:
        ans_k=k

print(ans_k)