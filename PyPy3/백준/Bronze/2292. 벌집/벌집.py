target = int(input())
n = 0
for i in range(0,44750):
    n+=i
    if target <= ( (n)*6 + 1):
        print(i+1 )
        break
