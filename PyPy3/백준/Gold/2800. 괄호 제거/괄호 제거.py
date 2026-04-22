from itertools import combinations

def get_combi(n):
    rtn=[]
    a=list(range(n))
    cnt=1
    for i in range(1,n+1):
        for x in combinations(a,i):
            rtn.append(tuple(x))
            cnt+=1
    return rtn  

def sol(s):
    N=s.count('(')
    stack=[]
    brace=[]
    for i,c in enumerate(s):
        if c in '()':
            stack.append((i,c))
            if len(stack)>1 and stack[-2][1]=='(' and stack[-1][1]==')':
                close,_=stack.pop()
                open,_=stack.pop()
                brace.append((open,close))

    brace.sort()

    l=get_combi(N)
    ans=set()
    for i in l:
        temp=s.copy()
        for j in i:
            a,b=brace[j]
            temp[a]=''
            temp[b]=''
        ans.add("".join(temp))
    ans=list(ans)
    ans.sort()
    print(*ans,sep='\n')
s=list(input())
sol(s)
