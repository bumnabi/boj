#누적합 리스트를 업데이트 한다
def update(psum,c):
    chk=[[0]*(W+1) for _ in range(H+1)]
    #chk[][]에 수정해야 하는 위치에 1을 입력
    for y in range(H):
        for x in range(W):
            chk[y+1][x+1]=int(c[y][x]!=arr[y][x])
    #누적합 list에 업데이트
    for y in range(1,H+1):
        line=0
        for x in range(1,W+1):
            line+=chk[y][x]
            psum[y][x]=psum[y-1][x]+line

#주어진 좌표를 기준으로 가로 K,세로 K크기의 (y1,x1)~(y2,x2) 영역에서 수정해야 하는 수를 return
def area(psum,y2,x2):
    y1,x1=y2-K+1,x2-K+1
    return psum[y2][x2]-psum[y2][x1-1]-psum[y1-1][x2]+psum[y1-1][x1-1]

#입력
mii=lambda:map(int,input().split())
H,W,K=mii()
arr=[input() for _ in range(H)]

#c1은 0,0 좌표가 black, c2는 0,0 좌표가 white
BW='BW' * (W//2+1)
WB='WB' * (W//2+1)
c1=[]
c2=[]
for i in range(H):
    if i%2==0:
        c1.append(BW)
        c2.append(WB)
    else:
        c1.append(WB)
        c2.append(BW)
#c1경우는 psum1 업데이트, c2경우는 psum2 업데이트
psum1=[[0]*(W+1) for _ in range(H+1)]
psum2=[[0]*(W+1) for _ in range(H+1)]
update(psum1,c1)
update(psum2,c2)

#누적합을 순회하며 가장 적은 횟수로 수정할 수 있는 곳을 찾는다
ans=10**8
for y in range(K,H+1):
    for x in range(K,W+1):
        c1=area(psum1,y,x)
        c2=area(psum2,y,x)
        ans=min(c1,c2,ans)
print(ans)