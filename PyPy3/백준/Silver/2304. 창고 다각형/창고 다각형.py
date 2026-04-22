
coord=[]
N=int(input())

max_y=0
for i in range(N):
    coord.append(list(map(int,input().split())))
    max_y=max(coord[-1][1],max_y)

coord.sort()

# print( max_y, coord,sep='\n')

s_x=0
s_y=0
answer=0
last_x=0
for x,y in coord:
    if y>=s_y:
        answer += y
        if s_y!=0:
            answer = answer + (x-s_x-1)*s_y
        s_x=x
        s_y=y
        last_x=x

s_x=0
s_y=0
for x,y in coord[::-1]:
    if y>=s_y:
        if last_x!=x: answer += y
        if s_y!=0:
            answer = answer + (s_x-x-1)*s_y
        s_x=x
        s_y=y
    if x==last_x: break
        
print(answer)