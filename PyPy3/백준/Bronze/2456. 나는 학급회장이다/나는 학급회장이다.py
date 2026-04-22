#후보 1,2,3의 점수를 저장할 리스트 선언
C1,C2,C3=[],[],[]

#후보별 데이타 추가
for i in range(int(input())):
    a,b,c = map(int,input().split())
    C1.append(a)
    C2.append(b)
    C3.append(c)

#점수를 역순으로 정렬 
C1.sort(reverse=True)
C2.sort(reverse=True)
C3.sort(reverse=True)

#총점,점수내역,후보번호 순으로 각 후보별 저장
data = [[sum(C1),C1,1],[sum(C2),C2,2],[sum(C3),C3,3]]
#총점 역순, 점수내역 역순 으로 정렬
data.sort(key=lambda x:(-x[0],[-i for i in x[1]]))

#0,1번 데이타의 총점과 점수 내역이 같다면 1등이 동점인 상황
if data[0][:2]==data[1][:2]:
    print(0,data[0][0])
#그렇지 않으면 1등의 번호와 총점 출력
else:
    print(data[0][2],data[0][0])