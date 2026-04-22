t=['Error','Equilateral','Isosceles','Scalene']
p=lambda:int(input())
a,b,c=sorted([p(),p(),p()])
i=3
if (a+b+c)!=180:i=0
elif a==b==c:i=1
elif a==b or b==c:i=2
print(t[i])