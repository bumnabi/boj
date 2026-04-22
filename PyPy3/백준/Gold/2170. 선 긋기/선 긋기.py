import sys
input=sys.stdin.readline

N=int(input())
arr=[ list(map(int,input().split())) for _ in range(N)]
arr.sort()

ans=0 #확정된 선의 길이는 ans에 누적
line=arr[0] #현재 그리는 중인 선은 line에 저장(x,y)

for x,y in arr[1:]:
    #line 연장
    if x<=line[1] and y> line[1]:
        line[1]=y
        # print('extend',line,(x,y))
    #기존에 line에 겹치지 않는 new line
    elif x>line[1]:
        #기존 라인 길이를 ans에 누적
        ans+=line[1]-line[0]
        #새로 그리는 line 초기화
        line=[x,y]
        # print('new',ans,line)

#기존에 그리던 line 정보를 ans에 누적
ans+=line[1]-line[0]

#결과 출력
print(ans)