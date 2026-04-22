# b가 a보다 작으면 True
def isswap(a,b):
    #1.길이 비교
    if len(a)>len(b): return True
    elif len(a)<len(b): return False
    #2.수의 합 비교
    sa,sb=0,0
    for i,j in zip(a,b):
        if '0'<=i<='9':
            sa+=int(i)
        if '0'<=j<='9':
            sb+=int(j)
    
    if sa>sb: return True
    elif sa<sb: return False
    
    #3.문자열 비교
    if a>b: return True
    
    return False

N=int(input())
l=[input() for _ in range(N)]
#bubble sort
for i in range(N-1):
    for j in range(N-1-i):
        if isswap(l[j],l[j+1]):
            l[j],l[j+1]=l[j+1],l[j]
print(*l,sep='\n')