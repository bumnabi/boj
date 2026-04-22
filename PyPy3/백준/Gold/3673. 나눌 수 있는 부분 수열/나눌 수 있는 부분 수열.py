import sys 
input = sys.stdin.readline 

mii = lambda : map(int, input().split())
C = int(input())
for _ in range(C):
    d, n = mii()
    arr = list(mii())
    #누적합의 나머지 갯수를 저장
    mod = [0] * d
    #나머지가 0인 경우는 처음 발생 위치부터 유효
    #다른 나머지값들은 두번째 값부터 유효
    #어떤 나머지 값 a 부터 이후에 다시 나머지값 a가 나왔다면 그 간격은 d의 배수이다
    mod[0] = 1
    ans = 0
    total = 0

    for a in arr:
        total = (total + a) % d
        ans += mod[total]
        mod[total] += 1

    print(ans)