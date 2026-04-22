#19940 피자오븐, 골드5
upside =[[0,0,0,0,0], # 0 
 [0,0,0,1,0], # 1
 [0,0,0,2,0], # 2
 [0,0,0,3,0], # 3
 [0,0,0,4,0], # 4
 [0,0,0,5,0], # 5
 [0,1,0,0,4], # 6
 [0,1,0,0,3], # 7
 [0,1,0,0,2], # 8
 [0,1,0,0,1], # 9
 ] 

# 목표보다 큰 0으로 끝나는 수에서의 간견
downside = [
 [0,0,0,0,0], # 0 
 [0,0,0,0,1], # 1-9
 [0,0,0,0,2], # 2-8
 [0,0,0,0,3], # 3-7
 [0,0,0,0,4], # 4-6
 [0,0,0,0,5], # 5-5 
 [0,0,1,4,0], # 6-4 
 [0,0,1,3,0], # 7-3
 [0,0,1,2,0], # 8-2
 [0,0,1,1,0], # 9-1
]

n = int(input())
nums = []

for i in range(n):
    nums.append(int(input()))

def micowave(m):

    # 어떤 수 x가 있을때 
    # x보다 작은쪽 수에서 접근하는 경우의 수
    # x보다 큰 수에서 접근하는 경우의 수로 나눠서 2가지 경우를 따져본다
    # upcase --------------------   
    h,t,tm,o,om=0,0,0,0,0
    m1 = m

    if m >= 60:
        h = m // 60
        m1 = m1 - 60*h
    
    if m >= 10:
        t = m1 //10
        m1 -= t*10

    upcase = [ h, t, tm, o,om]

    for i in range(5):
        upcase[i] += upside[m1][i]

    # print(upcase)
    # downcase --------------------
    h,t,tm,o,om=0,0,0,0,0
    m1=m
    h = ( m1 // 60 ) + 1
    tm = (h*60 - m1 ) // 10
    m1 = h*60 - (tm)*10 - m1 
    #print('>>',m1)

    downcase = [ h, t, tm, o,om]

    for i in range(5):
        downcase[i] += downside[m1][i]

    if sum(upcase) <= sum(downcase):
        print(*upcase)
    else:
        print(*downcase)
    # print(downcase)

for i in nums:
    micowave(i)