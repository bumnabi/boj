from math import gcd

a1,a2=map(int,input().split())
b1,b2=map(int,input().split())

c1=a1*b2+b1*a2
c2=a2*b2

while True:
  a=gcd(c1,c2)
  if a==1: break 
  c1=c1//a
  c2=c2//a

print(c1,c2)