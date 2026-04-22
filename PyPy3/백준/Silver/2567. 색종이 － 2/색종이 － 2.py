MAX=102  #테두리 판단을 쉽게 하기 위해서,종이의 영역을 넉넉하게 잡는다
arr=[[0]*MAX for _ in range(MAX)]

#색종이의 영역을 1로 표시
for _ in range(int(input())):
    x,y = map(int,input().split())
    for y1 in range(y,y+10):
        for x1 in range(x,x+10):
            arr[y1][x1]=1

dx=[0,0,-1,1]
dy=[1,-1,0,0]
answer=0

#모든 좌표를 검사
for y in range(1,MAX-1):
    for x in range(1,MAX-1):
        #색종이 위치면 상하좌우의 흰색 영역을 카운트 한다. 
        #모서리라면 좌상 과 같이 2개 모두 카운트 되어야 한다. 
        #해당 좌표는 가로,세로 모두 길이에 포함되기 때문
        if arr[y][x]==1:
            for i in range(len(dx)):
                if arr[y+dy[i]][x+dx[i]]==0:  
                    answer+=1

print(answer)