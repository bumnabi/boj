#번역체 때문에 문제 이해가 어려워서 그렇지 풀이는 간단하다. 
# 각 세대마다 분화 및 삭제되는 항목을 점차 점차 누적해 나간다
while 1:
    li = list(map(int, input().split()))
    if li[0] == 0:
        break
    n = 1
    for i in range(li[0]):
        sf = li[2*i + 1]
        p = li[2*i + 2]
        n = n*sf - p
    print(n)