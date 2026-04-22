mii=lambda:map(int,input().split())
y1,x1=mii()
y2,x2=mii()
y3,x3=mii()

y=y1
if y1==y3: y=y2
if y1==y2: y=y3

x=x1
if x1==x3: x=x2
if x1==x2: x=x3
print(y,x)