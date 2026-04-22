input()
O=''.join(input().split())*2
d={'1':'3','2':'4','3':'1','4':'2'}
R=''.join([d[i] for i in O][::-1])
A=[]
for _ in range(int(input())):
 x=''.join(input().split())
 if x in O or x in R:A.append(x)
print(len(A))
for v in A:print(*v)