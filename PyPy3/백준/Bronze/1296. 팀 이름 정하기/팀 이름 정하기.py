#연두이름과 팀이름으로 점수 계산 
def calc(name,team):
    rtn=1
    love='LOVE'
    #LOVE 조합  생성 
    for i in range(len(love)):
        for j in range(i+1,len(love)):
            # 해당 조합으로 점수 구하고 곱하기
            rtn *= (team.count(love[i]) + name.count(love[i]) \
                    + team.count(love[j]) + name.count(love[j]) )

    return (rtn % 100)

#입력 및 변수 초기화 
name=input()
N=int(input())

ans_score=-1 # 최고 점수 정보
ans_teams=[] # 정답 팀 리스트 (동점인 경우 여러개의 팀 이름이 저장)

# N번 반복 
for i in range(N):

    team=input()
    #해당 팀의 점수 계산 
    rtn=calc(name,team)

    #지금까지의 점수보다 더 큰 점수이면 
    if ans_score < rtn:
        #score 변수 변경 및 리스트 변경 (최대값이므로 기존 데이타는 무시)
        ans_score=rtn 
        ans_teams=[team]
    #최대값과 동점이면 리스트에 이름 추가
    elif ans_score == rtn:
        ans_teams.append(team)

#사전순으로 정렬 후 가장 작은값 출력
ans_teams.sort()
print(ans_teams[0])