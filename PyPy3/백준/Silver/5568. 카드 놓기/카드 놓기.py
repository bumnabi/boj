from itertools import permutations
#입력
N=int(input())
K=int(input())
arr=[input() for _ in range(N)]

ans=set()
# 길이가 K인 순열을 구하고
# 문자열로 변환 후 중복제거를 위해 집합에 추가한다
for i in permutations(arr,K):
    ans.add("".join(i))

print( len(ans) )