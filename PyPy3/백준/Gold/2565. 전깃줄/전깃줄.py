import sys, bisect
input = sys.stdin.readline

n = int(input().strip())
wires = [tuple(map(int, input().split())) for _ in range(n)]

# A 기준 정렬, B는 오름차순
wires.sort(key=lambda x: (x[0], x[1]))

# B에 대해 엄격 증가 LIS
tails = []  # tails[len] = 길이 len+1 LIS의 마지막 값의 최소치
for _, b in wires:
    i = bisect.bisect_left(tails, b)  # 엄격 증가 -> bisect_left
    if i == len(tails):
        tails.append(b)
    else:
        tails[i] = b

lis_len = len(tails)
print(n - lis_len)