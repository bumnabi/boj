from heapq import heappop as hpop, heappush as hpush
import sys
input=sys.stdin.readline
print=sys.stdout.write

N=int(input())
l=[int(input()) for _ in range(N)]

#h1은 중간값보다 크거나 같은 값을 저장
#h2는 중간값보다 작은 값을 저장(-를 붙여서 추가한다. 필요하면 가장 큰값을 꺼내서 h1으로 옮겨야 하기 때문)
#전체 개수가 
# : 홀수일때 h1은 h2보다 개수가 1 크고
# : 짝수일때 h1은 h2보다 개수가 2 크도록 관리
# ==> 그경우 h1[0] 값이 항상 정답
h1,h2=[],[]
for i in l:
    if not h1 or h1[0]<=i:
        hpush(h1,i)
        if len(h1)-len(h2)>=3:
            hpush(h2,-hpop(h1))
    else:
        hpush(h2,-i)
        if len(h1)==len(h2):
            hpush(h1,-hpop(h2))

    print(f'{h1[0]}\n')