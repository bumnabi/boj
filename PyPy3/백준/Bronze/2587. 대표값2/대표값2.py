#2587 대표값2, 브론즈2
n=[]

for i in range(5):
    n.append(int(input()))

n.sort()
print(int(sum(n)/5))
print(n[2])