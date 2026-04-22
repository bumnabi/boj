import sys 
read=sys.stdin.readline
for i in range(int(read())):
    l,r,s=map(int,read().split())

    if s-l < r-s:
        ans=1+(s-l-1)*2+2
    else:
        ans=1+(r-s-1)*2+1
    print(ans)