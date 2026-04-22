n=int(input())
#gear : 기어비를 계산할 변수
gear=1

#rotate_dir : 회전방향이 시계방향(0)인지, 반시계방향(1)인지 구분하는 변수
#초기값은 False임 (첫번째 바퀴가 시계방향으로 돌기 때문에)
rotate_dir=False

for i in range(n):
    a,b,d=map(int,input().split())
    #벨트형태 값이 1일때 회전방향을 바꿔준다
    if d==1:
        rotate_dir= not rotate_dir
    #기어비는 b만큼 곱해주고 a 만큼 나누면 된다
    gear = gear *b / a 

#True,False를 1,0 으로 변경
rotate_dir=1 if rotate_dir else 0 
# 결과 출력
print(rotate_dir, int(gear) )