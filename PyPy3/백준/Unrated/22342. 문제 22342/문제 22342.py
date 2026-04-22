#문제 설명이 너무 불친절
#초등학생들이 이걸 어떻게 이해하고 풀라는 건지.. 
#기본 input 값은 가중치 D 
# 앞열 y+1,y,y-1 값중 가장 큰 값이 : 저장값(save)
# 저장값 + 가중치 = 출력값(output) 
# save 값중 최대값이 answer 

import sys
input = sys.stdin.readline

M, N = map(int,input().split())

D = [list(map(int,input().strip())) for _ in range(M)]

# 저장 패딩 두고 저장
save = [[0] * (N+1) for _ in range(M+2)]
output = [[0] * (N+1) for _ in range(M+2)]

result = 0
# 열 순으로 탐색
for x in range(1,N+1):
    for y in range(1,M+1):
        # 3개 중 가장 큰 거
        save[y][x] = max(output[y-1][x-1],output[y][x-1],output[y+1][x-1])
        # 출력값 저장
        output[y][x] = save[y][x] + D[y-1][x-1]
        # 정답 갱신
        result = max(save[y][x],result)

print(result)