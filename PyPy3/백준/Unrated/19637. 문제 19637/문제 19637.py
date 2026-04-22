import sys 
from bisect import bisect_left as bl
input=sys.stdin.readline

character=[]
N,M=map(int,input().split())

for _ in range(N):
    label,level=input().split()
    level=int(level)
    idx=bl(character,[level])
    if idx >= len(character) or character[idx][0]!=level:
        character.append([int(level),label])

character.sort()
for _ in range(M):
    idx=bl(character,[int(input())])
    print(character[idx][1])