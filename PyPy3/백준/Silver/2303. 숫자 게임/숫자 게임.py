from itertools import combinations

#주어진 리스트로 이루어진 모든 3자리 조합을 구하고
#합계의 1의 자리 중 최대값을 리턴한다
def combi_sum(arr):
    rtn=0
    for l in combinations(arr,3):
        rtn=max(rtn,sum(l)%10)
    return rtn 

#입력 및 초기화 
max_sum=0
answer=0
N=int(input())
for i in range(N):
    v=combi_sum(list(map(int,input().split())))
    # 최대값 찾는 알고리즘으로 answer를 찾는다.
    # <= 점에 주의 값이 같은경우 번호가 큰 경우가 답이기 때문
    if max_sum <= v:
        max_sum=v
        answer=i+1

print(answer)