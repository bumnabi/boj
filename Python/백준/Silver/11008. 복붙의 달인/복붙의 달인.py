for _ in range(int(input())):
    a,b=input().split()
    paste_cnt=a.count(b)
    typing_cnt=len(a)-paste_cnt*len(b)
    print(paste_cnt + typing_cnt)