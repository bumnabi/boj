#입력 사분면번호를  y,x 형태로 좌표 변환, 좌표를 이동 및 계산, 
#계산된 좌표를 다시 사분면번호 문자열로 변환

#문자열을 y,x로 변환
def S_to_yx(s):
    W=2**N
    y=0
    x=0
    for v in s:
        W=W//2
        v=int(v)
        if v==1:
            x+=W
        elif v==3:
            y+=W
        elif v==4:
            x+=W
            y+=W
    return (y,x)

#y,x를 문자열로 변환
def yx_to_S(y,x):
    W=2**N
    s=''
    for i in range(N):
        W=W//2
    
        if y>=W and x>=W: 
            data=4
        elif y>=W and x<W: 
            data=3
        elif x>=W and y<W:
            data=1
        else:
            data=2
        if y>=W: y-=W
        if x>=W: x-=W

        s+=str(data)
    
    return s
#입력
N,S=input().split()
N=int(N)
X,Y=map(int,input().split())

#yx로 변환 및 이동
MAX=2**N
new_y,new_x=S_to_yx(S)
new_y-=Y
new_x+=X

#사분면좌표로 변환 및 출력
if 0<=new_y<MAX and 0<=new_x<MAX:
    print(yx_to_S(new_y,new_x))
else:
    print(-1)