def check(i,d):
    pi,ni=i-1,i+1
    #i바퀴의 회전 방향 저장
    r[i]=d
    #왼쪽 바퀴 회전 가능하면 check호출
    if 0<=pi<4 and not v[pi]:
        v[pi]=1
        if wheel[i][6]!=wheel[pi][2]:
            check(pi,-d)
    #오른쪽 바퀴 회전 가능하면 check 호출
    if 0<=ni<4 and not v[ni]:
        v[ni]=1
        if wheel[i][2]!=wheel[ni][6]:
            check(ni,-d)

#바퀴 i에 회전 d(1,-1)를 적용 
def rotate(i, d):
    if d==0: return
    if d==1:
        wheel[i] = wheel[i][-1:]+ wheel[i][:-1]
    else:
        wheel[i] = wheel[i][1:]+wheel[i][:1]

#입력
wheel=[list(input()) for _ in range(4)]
n=int(input())
move=[list(map(int,input().split())) for _ in range(n)]

#move에 따른 회전
for i,d in move:
    #각 바퀴의 회전방향 체크
    i-=1
    r=[0]*4
    v=[0]*4
    v[i]=1
    check(i,d)
    #체크결과인 r[]에 따라서 바퀴 회전
    for i in range(4):
        rotate(i,r[i])

#ans 계산
ans=0
point=[1,2,4,8]
for i in range(4):
    ans+= point[i] if int(wheel[i][0]) else 0
print(ans)