from itertools import permutations
N=int(input())
l=[list(map(int,input().split())) for _ in range(N)]
ans=-1
#1~8까지 숫자로 8자리 조합을 만든다.
nums=list(range(1,9))
for i in permutations(nums,8):
    #0번 선수는 항상 4번에 위치
    player=list(i)
    player.insert(3,0)

    #현재 조합의 점수를 계산. p는 현재 타자번호
    p=0
    point=0
    #이닝 만큼 반복
    for j in range(N):
        out=0
        base=[0,0,0] #3명의 주자 위치 정보
        #3 out이 될때까지 반복
        while out!=3:
            r=l[j][player[p]]
            
            if r==0: #out 경우
                out += 1
            elif r==4: #홈런 경우 , 주자수 만큼 점수
                point+=(3-base.count(0)+1)
                base=[0,0,0]
            else: # 안타인 경우
                if base[2]!=0: #첫번째 주자는 홈인
                    point+=1
                    base[2]=0
                #두번째 주자 진루
                if base[1]!=0: base[2]=base[1]+r
                #세번재 주자 진루
                if base[0]!=0: base[1]=base[0]+r
                #현재 타자 진루
                base[0]=r
                #두번재,세번째 타자가 홈인인지 판단
                for i in range(1,3):
                    if base[i]>=4:
                        point+=1
                        base[i]=0
            #다음 타자 번호 변경
            p+=1 
            p%=9
    ans=max(ans,point)

print(ans)