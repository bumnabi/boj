from collections import Counter
N,M=map(int,input().split())

cnt = Counter()
for _ in range(N):
    __ = int(input())
    for x in list(map(int,input().split())):
        cnt[x]+=1

stu=[ i for i in cnt.values() if i>=M]
print(len(stu) )