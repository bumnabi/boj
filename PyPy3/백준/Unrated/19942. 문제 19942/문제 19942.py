from itertools import combinations
N=int(input())
minimum=list(map(int,input().split()))
arr=[[0,0,0,0,0]]+[list(map(int,input().split())) for _ in range(N)]

nums=list(range(1,N+1))
ans_idxs=[16]
ans_cost=1000000
for i in range(1,N+1):
    for idxs in combinations(nums,i):
        s=[0,0,0,0,0]
        for j in idxs:
            for k,v in enumerate(arr[j]):
                s[k]+=v

        for m_v,s_v in zip(minimum,s):
            if m_v > s_v:  break 
        else:
            if ans_cost > s[-1]:
                ans_cost=s[-1]
                ans_idxs=list(idxs)
            elif ans_cost == s[-1] and ans_idxs > list(idxs):
                ans_idxs=list(idxs)

if ans_cost==1000000:
    print(-1)
else:
    ans_idxs.sort()
    print(ans_cost)
    print(*ans_idxs)