
def sol(nums):
    x1,y1,r1,x2,y2,r2 = nums 

    r3 = (abs(x1-x2)**2 + abs(y1-y2) ** 2 ) ** 0.5

    #aprint(r1,r2,r3)    
    if r3 == 0 and r1==r2:
        return -1
    elif r3 + r2 < r1 or r3 + r1 < r2:
        return 0
    elif r1 + r2 > r3 > abs(r1-r2):
        return 2
    elif r1 + r2 == r3 or r1 +r3==r2 or r2+r3 == r1:
        return 1
    elif r1 + r2 < r3:
        return 0

n = int(input())

for i in range(n):

    axis = list(map(int,input().split()))
    print( sol(axis) )