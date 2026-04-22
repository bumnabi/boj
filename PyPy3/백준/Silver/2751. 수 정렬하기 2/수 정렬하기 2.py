import sys

# input
input = sys.stdin.readline
n = int(input())
nums = [int(input()) for _ in range(n)]
nums.sort()

# output
print = sys.stdout.write
for i in range(n):
    print(str(nums[i])+'\n')
