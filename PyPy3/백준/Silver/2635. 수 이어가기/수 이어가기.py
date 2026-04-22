def sol(N):
    ans_i = 0
    ans_nums=[]
    for i in range(1,N+1):
        temp=[N,i]
        while True:
            a=temp[-2]-temp[-1]
            if a >=0: 
                temp.append(a)
            else:
                break
        if ans_i<len(temp):
            ans_i=len(temp)
            ans_nums=temp.copy()
    print(ans_i)
    print(*ans_nums)

sol(int(input()))