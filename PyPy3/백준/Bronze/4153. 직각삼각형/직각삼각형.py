while True:
    l=list(map(int,input().split()))
    if sum(l)==0: break
    l.sort()
    a,b,c=l
    
    if a*a + b*b == c*c:
        print('right')
    else:
        print('wrong')