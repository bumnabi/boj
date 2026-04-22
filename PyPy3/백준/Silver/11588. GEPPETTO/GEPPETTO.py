def check(n,bad_combi):
    s=bin(n)[2:]
    l=set()

    for i,v in enumerate(s[::-1]):
        if int(v): l.add(i+1)

    for k1,k2 in bad_combi:
        if k1 in l and k2 in l:
            return False
    return True 

def solution(n,m):
    bad_combi=set()
    for _ in range(m):
        a,b=map(int,input().split())
        a,b=min(a,b),max(a,b)
        bad_combi.add( (a,b) )

    ans=0
    for i in range(2<<(n-1)):
        if check(i, bad_combi): ans+=1

    print(ans)

n,m=map(int,input().split())
solution(n,m)