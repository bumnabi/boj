def bf(start,end):
    INF=float('inf')
    money=[-INF]*n
    money[start]=income[start]

    for i in range(1,n+100):
        for s,e,c in arr:
            new_cost=money[s]-c+income[e]

            if money[s]==-INF: continue
            elif money[s] == INF:
                money[e] = INF
            elif new_cost > money[e]:
                money[e]=new_cost
                if i>=n:
                    money[e]=INF
        
    if money[end]==INF:
        print('Gee')
    elif money[end]==-INF:
        print('gg')
    else:
        print(money[end])
    #print(money)
if __name__=='__main__':
    n,start,end,m=map(int,input().split())

    arr=[]
    for i in range(m):
        arr.append(tuple(map(int,input().split())))
    income=list(map(int,input().split()))
    bf(start,end)