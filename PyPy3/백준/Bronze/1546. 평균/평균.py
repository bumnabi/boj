#1546 평균,브론즈1
n=int(input())
nums=list(map(int,input().split()))

m=max(nums)
s=0
for i in nums:
    s+=(i*100/m)

print(s/n)