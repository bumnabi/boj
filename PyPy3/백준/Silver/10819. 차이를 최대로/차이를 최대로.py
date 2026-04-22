import itertools as it 

n=int(input())
arr=list(map(int,input().split()))

answer=-10000000
for nums in it.permutations(arr):
    temp=0
    for i in range(n-1):
        temp+=abs(nums[i]-nums[i+1])
    answer=max(temp,answer)

print(answer)