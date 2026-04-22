from collections import deque 

def solve():
    H,W=map(int,input().split())

    #테두리를 모두 방문가능한 길인 .로 두른다
    arr=[]
    arr.append('.'*(W+2))
    for _ in range(H):
        row='.'+input()+'.'
        arr.append(row)
    arr.append('.'*(W+2))

    H+=2
    W+=2
    #key 보유 여부를 저장
    key=[False]*26
    #추후 방문해야 하는 문을 저장(당장 열쇠가 없어 방문할 수 없는 문)
    door=[[] for _ in range(26)]
    #방문 여부 저장
    v=[[False]*W for _ in range(H)]
    ans=0

    #보유하고 있는 열쇠 등록
    for k in input():
        if k=='0': break
        key[ord(k)-97]=True

    #시작점 추가
    Q=deque()
    Q.append((0,0))
    v[0][0]=True

    dy,dx=[-1,1,0,0],[0,0,-1,1]
    while Q:
        y,x=Q.popleft()
        # print('Q:',(y,x))
        for i in range(4):
            ny,nx=y+dy[i],x+dx[i]

            if 0<=ny<H and 0<=nx<W and arr[ny][nx]!='*' and not v[ny][nx]:
                #대문자이면고 Key가 있으면 방문등록,Key가 없으면 추후 방문할 문으로 등록
                value=arr[ny][nx]
                if 'A'<=value<='Z': 
                    idx=ord(value)-65
                    if key[idx]:
                        # print('door open:',value)
                        v[ny][nx]=True
                        Q.append((ny,nx))
                    else:
                        door[idx].append((ny,nx))
                        # print('door append', value, (ny,nx))
                    continue
                # ny,nx == 소문자 $ . 경우 방문 Q에 추가  
                Q.append((ny,nx))
                v[ny][nx]=True

                #key를 찾았으면 키 등록
                if 'a'<=value<='z':
                    idx=ord(value)-97
                    key[idx]=True
                    #방문가능한 문은 방문 Q에 추가
                    # print('key found',value,door[idx])
                    while door[idx]:
                        Q.append(door[idx].pop())
                #문서이면 ans 추가
                elif value=='$':
                    # print('>>>>> $ ',(ny,nx))
                    ans+=1
    print(ans)

#1. 테두리를 .으로 두른다.
#2. key에 보유 열쇠 등록
#3. 열쇠가 있는 문이면 방문, 없는 문이면 나중에 방문할 문으로 저장
#4. 열쇠를 찾으면 열쇠등록, 방문가능한 문 방문
#5. 서류를 찾으면 ans 증가
for _ in range(int(input())):
    solve()