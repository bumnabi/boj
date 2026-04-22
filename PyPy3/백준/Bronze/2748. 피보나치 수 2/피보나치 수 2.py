dp=[0,1]
for _ in range(int(input())-1):
    dp.append(dp[-2]+dp[-1])
print(dp[-1])