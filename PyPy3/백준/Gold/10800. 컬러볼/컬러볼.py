#모범답안 : 구현이 참 간단
import sys
input=sys.stdin.readline
print=sys.stdout.write

N=int(input())
balls = []
#공을 size로 정렬
for i in range(N):
    color, size = map(int,input().split())
    balls.append((size, color, i))
balls.sort()

tot = 0
prefix = [0]*(N+1)
ans = [0]*N
j = 0
#정렬된 공의 크기순으로 순회
for i in range(N):
    size, color, idx = balls[i]
    #현재 공의 size보다 작은 
    # 모든 공의 누적합 및 같은 색상의 누적합을 구하고 ans[idx]를 구한다.
    while balls[j][0] < size:
        s, c, _ = balls[j]
        tot += s
        prefix[c] += s
        j += 1
    ans[idx] = tot - prefix[color]

print('\n'.join(map(str, ans)))