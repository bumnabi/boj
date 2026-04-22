from collections import Counter

def backtrakcing(last,depth):
    if depth==len(s):
        return 1

    rtn=0
    for i in cnt:
        if cnt[i] and last!=i:
            cnt[i]-=1
            rtn+=backtrakcing(i,depth+1)
            cnt[i]+=1
    return rtn

s=input()
cnt=Counter(s)

print(backtrakcing('',0))