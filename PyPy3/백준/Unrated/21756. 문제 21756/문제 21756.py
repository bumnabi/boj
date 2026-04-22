n = int(input())

nums = [i for i in range(1,n+1)]

while(len(nums)!=1):
    nums = nums[1::2]
print(nums[0])