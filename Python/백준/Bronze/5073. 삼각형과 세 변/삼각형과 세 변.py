while True:
    a,b,c=sorted(list(map(int,input().split())))
    if a+b+c==0: break
    if a+b<=c: x='Invalid'
    elif a==c: x='Equilateral'
    elif a==b or b==c: x='Isosceles'
    else: x='Scalene'
    print(x)