#2526 싸이클, 브론즈1
n,p=map(int,input().split())
nums=[]

n2 = n 
while True:
    n2 = n2*n%p
    #print('>>', n2)
    if n2 in nums:
        print( len(nums)-nums.index(n2) )
        break 
    else:
        nums.append(n2)