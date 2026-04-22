area=[0,4,6]
for i in range(3,81):
    area.append(area[-2]+area[-1])
print(area[int(input())])