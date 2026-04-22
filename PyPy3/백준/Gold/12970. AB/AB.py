N,K=map(int,input().split())

ans_len=100000
ans_str=''

for i in range(1,int(K**0.5)+1):
    temp=0
    mok=K//i
    remain=K%i
    if remain==0:
        temp=i*'A'+'B'*mok
    else:
        temp='A'*remain+'B' + (i-remain)*'A'+'B'*mok

    if ans_len>len(temp):
        ans_len=len(temp)
        ans_str=temp

if K==0:
    print('B'*N)
elif N < ans_len:
    print(-1)
else:
    ans_str = (N-ans_len)*'B' + ans_str
    print(ans_str)