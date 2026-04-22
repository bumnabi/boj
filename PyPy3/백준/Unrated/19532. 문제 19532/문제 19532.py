def sol():
    for y in range(-999,1000):
        for x in range(-999,1000):
            if a*x + b*y == c and d*x + e*y == f:
                print(x,y)
                return 

a,b,c,d,e,f = map(int,input().split())
sol()