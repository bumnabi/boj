x=int(input())

shortest_stick=64
cur_stick = 0
ans=0
sticks=[]
while True:
    if cur_stick == x: break 
    elif cur_stick < x:
        if cur_stick + shortest_stick > x: 
            shortest_stick//=2 
            continue 
        cur_stick += shortest_stick
        ans+=1

        sticks.append(shortest_stick)

print(ans)
#print(*sticks)