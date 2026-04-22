from itertools import permutations

def f_div(n,m):
    if n<0:
        rtn=-(-n//m)
    else:
        rtn=n//m
    return rtn

# n : depth
# accum : 누적 계산값
# sum~div : 연산자 개수
def dfs(n,accm,sum,sub,mul,div):
    global ans_max,ans_min

    if n==N-1:
        ans_max=max(accm,ans_max)
        ans_min=min(accm,ans_min)
        return

    if sum>0: dfs(n+1,accm+nums[n+1],sum-1,sub,mul,div)
    if sub>0: dfs(n+1,accm-nums[n+1],sum,sub-1,mul,div)
    if mul>0: dfs(n+1,accm*nums[n+1],sum,sub,mul-1,div)
    if div>0: dfs(n+1,f_div(accm,nums[n+1]),sum,sub,mul,div-1)

N=int(input())
nums=list(map(int,input().split()))
sum,sub,mul,div=map(int,input().split())

ans_max=-10**10
ans_min=10**10

dfs(0,nums[0],sum,sub,mul,div)
print(ans_max)
print(ans_min)