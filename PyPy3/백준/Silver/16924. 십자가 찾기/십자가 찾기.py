#y,x 좌표에 십자 모양이 check되어, 길이 l 만큼을 0으로 업데이트 한다
def update(y,x,l):
    dy,dx=[-1,1,0,0],[0,0,-1,1]
    tbl[y][x]=0    
    for i in range(1,l+1):
        for j in range(4):
            ny,nx=y+dy[j]*i,x+dx[j]*i
            tbl[ny][nx]=0

#주어진 좌표를 중심으로 십자모양인지 판단
#십자 변의 길이 1~100까지 순차적으로 판단한다
def check(y,x):
    dy,dx=[-1,1,0,0],[0,0,-1,1]
    for i in range(1,101):
        success=True
        for j in range(4):
            ny,nx=y+dy[j]*i,x+dx[j]*i

            if not (0<=ny<h and 0<=nx<w) or arr[ny][nx]=='.':
                success=False 
                break

        if success:
            ans.append((y+1,x+1,i))
            update(y,x,i)
        else:
            break

#입력
h,w=map(int,input().split())
arr=[list(input()) for _ in range(h)]

# tbl=방문여부를 저장 : 선언 및 초기화
tbl=[[0]*w for _ in range(h)]
ans=[]
for y in range(h):
    for x in range(w):
        tbl[y][x]= 0 if arr[y][x]=='.' else 1

# + 모양을 찾는다
for y in range(h):
    for x in range(w):
        if arr[y][x]=='*':
            check(y,x)

# tbl에 1이 남아 있으면 fail 
for y in range(h):
    if sum(tbl[y])>0:
        print(-1)
        break
# 성공인 경우 ans 출력
else:
    print(len(ans))
    for row in ans:
        print(*row)
