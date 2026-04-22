#1992 쿼드트리, 실버1 

n=int(input())
arr=[]
for i in range(n):
    arr.append(list(input()))

#fn : quad tree
def fn(n,y,x):
    if n==1:
        return arr[y][x]
    else:
        n = n//2
        c1=fn(n, y,x)
        c2=fn(n, y,x+n)
        c3=fn(n, y+n,x)
        c4=fn(n, y+n,x+n)

        if c1==c2==c3==c4 and len(c1)==1:
            return c1
        else:
            return '('+c1+c2+c3+c4 +')' 

print( fn(n,0,0) )