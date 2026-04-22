#17614 369
n = int(input())

c=0
for i in range(3,n+1):
    for j in str(i):
        if j in '369':
            c+=1 

print(c)