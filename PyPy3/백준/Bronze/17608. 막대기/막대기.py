l = []
n =int(input())

for i in range(n):
    l.append(int(input()))

ans = 1  # 첫번째 기둥은 항상 보이므로 1로 초기화
# 역순으로 순회하며 점점 큰 기둥들의 개수를 카운트 한다.
# (최대값 찾는 알고리즘)
max_h = l[-1]
for i in l[::-1]:
    if max_h < i:
        max_h = i
        ans+=1

print(ans)