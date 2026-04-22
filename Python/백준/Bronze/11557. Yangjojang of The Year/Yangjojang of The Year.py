for _ in range(int(input())):
    ans=-1
    ans_name=''
    for i in range(int(input())):
        S,L=input().split()
        L=int(L)
        if ans<L:
            ans=L
            ans_name=S
    
    print(ans_name)