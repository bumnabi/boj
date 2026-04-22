#11866
n, k = map(int, input().split())
nums = [i for i in range(1,n+1)]

i = 0 
result = []
while nums:
    i += (k-1) 
    i %= len(nums)
    result.append( nums.pop(i) )

print('<', end='')
for i in result[:-1]:
    print(i,end=', ')
print(f'{result[-1]}>', end='')