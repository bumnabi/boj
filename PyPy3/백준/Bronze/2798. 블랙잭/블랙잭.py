#2798 블랙잭
from itertools import combinations

n,m = map(int,input().split())
nums = list(map(int,input().split()))

l=list(combinations(nums,3))
max1=-1
for i in l:
    temp = sum(i)
    if max1<temp and temp<=m:
        max1=temp 

print(max1)