from collections import Counter

N=int(input())
all=Counter(input().split())
used=list(input().split())

for i in used:
    del all[i]

for i in all.keys():
    print(i)