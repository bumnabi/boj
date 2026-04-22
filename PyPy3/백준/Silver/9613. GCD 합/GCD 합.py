import math 
import itertools as it 

for _ in range(int(input())):
    ans=0
    arr=list(map(int,input().split()))
    for a,b in it.combinations(arr[1:],2):
        ans+=math.gcd(a,b)

    print(ans)