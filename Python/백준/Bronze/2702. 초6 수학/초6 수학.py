from math import gcd, lcm
for i in range(int(input())):
    a,b=map(int,input().split())
    print(lcm(a,b),gcd(a,b))