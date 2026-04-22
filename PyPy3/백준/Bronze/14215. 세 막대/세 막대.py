#14215 세 막대

nums = list(map(int,input().split()))

m1 = max(nums)
m23 = sum(nums) - m1

if m1 >= m23:
    print(m23*2 - 1 ) #m1 = m23 -1 
else:
    print(sum(nums))