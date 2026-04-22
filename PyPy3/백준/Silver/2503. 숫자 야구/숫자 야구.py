from itertools import permutations
N=int(input())
arr=[]
for _ in range(N):
    arr.append(input().split())

nums=[1,2,3,4,5,6,7,8,9]
def check(n,v,s,b):
    strike=0
    for i,j in zip(n,v):
        if i==j: strike+=1 

    ball=0
    if n[0] in v[1:]: ball+=1 
    if n[1] in [v[0],v[2]]: ball+=1 
    if n[2] in v[:2]: ball+=1 

    if strike==int(s) and ball==int(b):
        return True 
    
    return False 

answer=0
for a,b,c in permutations(nums,3):
    n=a*100+b*10+c
    for v,s,b in arr:
        if not check(str(n),v,s,b): break
    else:
        answer+=1

print(answer)