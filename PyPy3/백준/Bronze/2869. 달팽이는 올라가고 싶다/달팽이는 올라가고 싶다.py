#2869 달팽이,브론즈1
a,b,v=map(int,input().split())

#v-a 위치(마지막 걸음 전) 까지의 day를 구한다. 
before_last_step = (v-a)//(a-b)
#나머지가 있으면 하루 더
if (v-a)%(a-b) !=0:
    before_last_step  += 1
#마지막 걸음을 더하고 출력
print( before_last_step + 1) 