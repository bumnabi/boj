N, X = map(int, input().split())

# 불가능 판정
if X < N or X > 26 * N: print("!");exit(0)

R = X - N          # 'A'들을 기본으로 깔았을 때 추가로 채워야 할 합
q, r = divmod(R, 25)  # 오른쪽에서 Z로 바꿀 개수, 그 다음 자리에서 더할 나머지

# 사전순 최소: 왼쪽은 A, 끝쪽에 (r>0이면 A+r), 맨 오른쪽 q개는 Z
left_A = N - q - (1 if r > 0 else 0)
ans = "A" * left_A + (chr(ord('A') + r) if r > 0 else "") + "Z" * q
print(ans)