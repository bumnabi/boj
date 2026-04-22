from bisect import bisect_left as bl, bisect_right as br
import sys
input=sys.stdin.readline
print=sys.stdout.write

IDX=lambda a:ord(a)-97

tbl=[[] for _ in range(26)]
for i,v in enumerate(input().strip()):
    tbl[IDX(v)].append(i)

n=int(input())
for _ in range(n):
    a,s,e=input().split()
    a,s,e=IDX(a),int(s),int(e)
    print(str(br(tbl[a],e) - bl(tbl[a],s))+'\n')