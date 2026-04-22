N=int(input())
arr=list(map(int,input().split()))

prev=arr[0]
ans_inc=1
ans_dec=1
inc_cnt=1
dec_cnt=1
for i in arr[1:]:

    inc_cnt = inc_cnt+1 if prev<=i else 1
    dec_cnt = dec_cnt+1 if prev>=i else 1

    ans_inc=max(ans_inc,inc_cnt)
    ans_dec=max(ans_dec,dec_cnt)

    prev=i

print(max(ans_inc,ans_dec))