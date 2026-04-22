
y,x=1,1

dy,dx=[0,1,1,-1],[1,-1,0,1]

N=int(input())
cnt=1
d=0
while N!=cnt:
    while N!=cnt:
        ny=y+dy[d%4]
        nx=x+dx[d%4]

        if ny <1 or nx < 1: 
            d+=1
            if d==4: d=0
            break 
        
        y,x=ny,nx
        cnt+=1
        if d==0 or d==2:
            d+=1
            break 

print(f'{y}/{x}')