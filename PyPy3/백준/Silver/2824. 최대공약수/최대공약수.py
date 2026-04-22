from math import gcd

il = lambda : (int(input()),list(map(int,input().split())))
N,nl= il()
M,ml= il()

A=1
for i in nl: A*=i

B=1
for i in ml: B*=i

ans=f'{gcd(A,B)}'
if len(ans)>9: ans=ans[-9:]
print(ans)