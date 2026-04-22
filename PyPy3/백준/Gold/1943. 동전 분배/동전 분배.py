
def solve(n,coins,target):
    dp=[True]+[False]*target

    for value,cnt in coins:
        for i in range(target,-1,-1):
            if i-value>=0 and dp[i-value]:
                for j in range(1,cnt+1):
                    new_value=i-value+j*value
                    if new_value > target:
                        break
                    else:
                        dp[new_value]=True

    return dp[-1]

for _ in range(3):
    n=int(input())
    l=[]
    max_cnt=0
    total=0
    for __ in range(n):
        cost,cnt = map(int,input().split())
        max_cnt=max(cnt,max_cnt)
        total+=cnt*cost
        l.append([cost,cnt])
    
    if total%2==1: 
        print(0)
        continue

    print( 1 if solve(n,l,total//2) else 0)