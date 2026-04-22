a = int(input())
B = list(map(int,input().split()))

ans=0
gugan_begin=gugan_end=0
for i in range(len(B) - 1):
    if B[i] < B[i+1]:
        if gugan_begin==0:
            gugan_begin = B[i]

        gugan_end = B[i+1]
    else:
        ans = max(ans , gugan_end- gugan_begin)
        gugan_begin=gugan_end=0

ans = max(ans , gugan_end- gugan_begin)

print(ans)