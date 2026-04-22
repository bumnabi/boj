#주어진 좌표를 중심으로 십자모양으로 값 업데이트
def setCheck(y,x,v):
    check[y][x]=v
    check[y-1][x]=v
    check[y+1][x]=v
    check[y][x-1]=v
    check[y][x+1]=v

#주어진 좌표를 중심으로 십자모양 놓을때 겹쳐지면 return True 
def checkDup(y,x):
    if check[y][x]: return True
    if check[y-1][x]: return True
    if check[y+1][x]: return True
    if check[y][x-1]: return True
    if check[y][x+1]: return True

    return False

#현재의 cost 값 구하기
def getcost():
    rtn=0
    for y in range(N):
        for x in range(N):
            if check[y][x]:
                rtn+=arr[y][x]
    return rtn

#입력
N=int(input())
arr=[list(map(int,input().split())) for _ in range(N)]

#3개 십자 모양을 배치하는 모든 경우를 시험해본다.
ans=10**10

#첫번째 십자
for y1 in range(1,N-1):
    for x1 in range(1,N-1):
        check=[[0]*N for _ in range(N)]
        #y1,x1 중심으로 십자 배치하고 1로 설정
        setCheck(y1,x1,1)
        
        #두번째 십자 
        for y2 in range(1,N-1):
            for x2 in range(1,N-1):
                #해당 좌표에 배치할때 겹치면 continue 
                if checkDup(y2,x2): continue
                #겹치지 않으면 1로 설정
                setCheck(y2,x2,1)           

                #세번째 십자
                for y3 in range(1,N-1):
                    for x3 in range(1,N-1):
                        #해당 좌표에 배치할때 겹치면 continue 
                        if checkDup(y3,x3): continue
                        #겹치지 않으면 1로 설정
                        setCheck(y3,x3,1)
                        
                        #cost 계산 및 ans update 
                        cost=getcost()
                        ans=min(ans,cost)
                        #해당 좌표의 십자모양을 0으로 원복
                        setCheck(y3,x3,0)
                #해당 좌표의 십자모양을 0으로 원복
                setCheck(y2,x2,0)
#결과 출력
print(ans)