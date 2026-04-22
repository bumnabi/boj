from heapq import heappush as hpush, heappop as hpop 
import sys 

input=sys.stdin.readline

N,P=map(int,input().split())
l=list(map(int,input().split()))

hsum=0
ans=[]
heap=[]
for i in l:    

    hpush(heap,i)
    hsum+=i 

    if hsum>P:
        while hsum>P:
            last=hpop(heap)
            hsum-=last

        if hsum!=P:
            hpush(heap,last)
            hsum+=last
    
    if hsum<P:
        ans.append(-1)
    else:
        ans.append(len(heap))

print(*ans)