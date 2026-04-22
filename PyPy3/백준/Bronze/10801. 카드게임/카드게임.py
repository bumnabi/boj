#10801 카드게임, 브론즈 2
a=list(map(int,input().split()))
b=list(map(int,input().split()))

#승패 카운트
cnt_a=cnt_b=0
for a1,b1 in zip(a,b):
    if a1 > b1:
        cnt_a+=1 
    elif a1 < b1:
        cnt_b+=1
#결과 출력
if cnt_a > cnt_b:
    print('A')
elif cnt_a < cnt_b:
    print('B')
else:
    print('D')