from collections import Counter
def mii():
    return map(int,input().split())

def solve():
    ans=0
    for i,row in enumerate(arr):
        cur=i+1
        result=Counter(row)
        move=0
        for key,v in result.items():
            if key>cur:
                move+=(key-cur)*v
            elif key<cur:
                move+=(N+key-cur)*v
        ans=max(move,ans)

    ans=int(ans<=Q)

    return ans

N,K,Q=mii()
arr=[list(mii()) for _ in range(N)]
print(solve())