def fn(n,idx,depth):
    if n==0: 
        global ans 
        ans = min(ans,depth)
        return True
    elif n<0:
        return False
    
    for i in range(idx,len(tbl)):
        if tbl[i] <= n and depth+1<ans:
            fn( n-tbl[i], i,depth+1)

    return False

tbl= [i*i for i in range(223,0,-1)]
n = int(input())
ans=10000000000
fn(n,0,0)
print(ans)