import sys
input = sys.stdin.readline

N = int(input().strip())
top = input().strip()
bot = input().strip()

# 경계: N == 1도 아래 로직으로 자연 처리됩니다.
up = True
down = (bot[0] == 'L')

for i in range(1, N - 1):
    up_next = down_next = False
    if up:
        if top[i] == 'I':
            up_next = True
        if top[i] == 'L' and bot[i] == 'L':
            down_next = True
    if down:
        if bot[i] == 'I':
            down_next = True
        if top[i] == 'L' and bot[i] == 'L':
            up_next = True
    up, down = up_next, down_next
    if not up and not down:  # 더 진행 불가 시 조기 종료(미세 최적화)
        break

ok = down or (up and top[N - 1] == 'L')
print("YES" if ok else "NO")
