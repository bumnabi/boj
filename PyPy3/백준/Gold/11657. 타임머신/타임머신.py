def bellman_ford(start):
    inf=float('inf')
    dist=[inf]*(n+1)
    dist[start]=0

    for i in range(1,n+1):
        for s,e,d in arr:
            if dist[s]==inf: continue 
            next_dist = dist[s]+d 

            if next_dist < dist[e]:
                dist[e]=next_dist

                if i==n:
                    print(-1)
                    return 
    
    for d in dist[2:]:
        print(d if d!=inf else -1)

if __name__=='__main__':
    n,m=map(int,input().split())
    arr=[]
    for _ in range(m):
        arr.append( tuple(map(int,input().split())))

    bellman_ford(1)