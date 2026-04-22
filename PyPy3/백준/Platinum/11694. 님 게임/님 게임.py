N = int(input().strip())
l = list(map(int, input().split()))

nim_sum = 0
for x in l: 
    nim_sum ^= x

if sum(l)==N: # 모든 더미가 크기 1인 경우
    if N % 2 == 1:
        print("cubelover")
    else:
        print("koosaga")
else: # 일반 님 게임과 동일한 판정
    if nim_sum != 0:
        print("koosaga")
    else:
        print("cubelover")
