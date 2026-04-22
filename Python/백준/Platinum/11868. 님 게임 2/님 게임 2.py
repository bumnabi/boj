N = int(input().strip())
l = list(map(int, input().split()))

nim_sum = 0
for x in l: 
    nim_sum ^= x

if sum(l)==N:# 모든 더미가 크기 1인 경우
    if N % 2:
        print("koosaga")
    else:
        print("cubelover")
else:
    if nim_sum:
        print("koosaga")
    else:
        print("cubelover")