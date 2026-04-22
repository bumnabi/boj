import sys 
def read():
    return sys.stdin.readline().strip().split() 

n,m=map(int,read())
idx = [ i for i in range(n+1)]
for i in range(m):
    a,b,c=map(int,read())

    while not idx[b]==b:
        b=idx[b]
    while not idx[c]==c:
        c=idx[c]

    if a == 0:
        idx[c] = b
    else:
        if b==c:
            print('YES')
        else:
            print('NO')