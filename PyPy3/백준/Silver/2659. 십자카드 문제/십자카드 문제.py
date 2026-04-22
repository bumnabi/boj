# return : 입력값(리스트자료형)의 clock number
def get_clock_num(l):
    a,b,c,d=l
    return min([ int(a+b+c+d),int(b+c+d+a),int(c+d+a+b),int(d+a+b+c)])

#입력값의 시계값 구하기 
clock_n=get_clock_num( input().split() )

ans=0
# 1111부터 입력값까지 모든 수를 카운트 
# 0이 포함된 수는 시계수를 구하면 v와 달라지기 때문에 자동으로 카운트 되지 않는다. 
for v in range( 1111,clock_n+1):
    #v가 시계수이면 카운트
    if get_clock_num(list(str(v)))==v:
        ans+=1

print(ans)