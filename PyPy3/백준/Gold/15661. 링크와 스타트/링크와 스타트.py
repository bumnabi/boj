#14889 스타트와 링크, 실버1
from itertools import combinations

def get_power(persons):
    power = 0
    for j in combinations(persons, 2):
        power += hash[j]
    
    #print(persons,power)
    return power 

#입력
n = int(input())
arr = []
for i in range(n):
    arr.append(list(map(int,input().split())))

#전역변수 초기화 
hash = {}  
# 모든 i,j 두 사람 조합의 능력치를 저장
for i in range(n):
    for j in range(n):
        if i != j:
            hash[(i,j)] = arr[i][j] + arr[j][i]
#모든 back number 정보
back_no = [i for i in range(n)]

min1 = 10**10
#2팀을 만들 수 있는 모든 경우의 수를 구한다.  
combi=[]

for i in range(2,n//2+1):
    combi += list(combinations(back_no, i ))

#리스트에서 절반까지만 slicing 하는 이유는 
#for문 내에서 집합연산으로 나머지 인원을 구하기 때문
#즉, 모든 team1, team2 조합을 구하고 power를 계산한다.
for team1 in combi:#[:len(combi)//2+1]:
    power1 = get_power(team1)
    
    team2 = set(back_no) - set(team1) 
    power2 = get_power(team2)
    
    min1 = min([abs(power1-power2),min1])

#최소값 출력
print(min1)