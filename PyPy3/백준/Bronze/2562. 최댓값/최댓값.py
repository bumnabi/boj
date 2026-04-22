max1=-1
idx=-1
for i in range(1,10):
    n=int(input())

    if n>max1:
        max1=n
        idx=i

print(max1)
print(idx)