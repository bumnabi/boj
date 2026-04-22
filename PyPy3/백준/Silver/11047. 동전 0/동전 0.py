#11047 동전 0
n,target=map(int,input().split())
moneys=[]

for i in range(n):
    moneys.append(int(input()))
answer = 0
for i in moneys[::-1]:
    answer += target // i
    target %= i

print(answer)