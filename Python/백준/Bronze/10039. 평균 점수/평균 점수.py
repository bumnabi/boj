l=[]
for _ in range(5):
    a=int(input())
    l.append(a if a>=40 else 40)
print(sum(l)//5)