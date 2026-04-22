#10162 전자레인지
t = int(input())

answer = [0,0,0]
#큰 값 부터 차례로 나눈 몫을 구한다.
for i,v in enumerate([300,60,10]):
    answer[i] = t // v
    t = t % v
    
    if t < 10:
        break 

# 짜투리가 있으면 -1
if t > 0: 
    print( -1 )
else:
    print(*answer)
