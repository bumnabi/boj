import sys 
read=sys.stdin.readline
N,M=map(int,read().strip().split())
dict={ read().strip():True for _ in range(N) }

ans=0
for _ in range(M):
    a = read().strip()
    if a in dict: ans+=1

print(ans)