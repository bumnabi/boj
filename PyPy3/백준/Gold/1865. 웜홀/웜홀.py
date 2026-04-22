def bellman_ford(n,m,w):
    arr=[]
    INF=10**9
    time=[INF]*(n+1)
    time[1]=0
    for _ in range(m):
        s,e,t=map(int,input().split())
        arr.append((s,e,t))
        arr.append((e,s,t))
    
    for _ in range(w):
        s,e,t=map(int,input().split())
        arr.append((s,e,-t))

    for i in range(1,n+1):
        for s,e,t in arr:
            
            next_time=time[s]+t
            if next_time < time[e]:
                time[e] = next_time 

                if i==n:
                    return True

    return False

if __name__=='__main__':
    tc=int(input())

    for _ in range(tc):
        n,m,w=map(int,input().split())
        print( 'YES' if bellman_ford(n,m,w) else 'NO')