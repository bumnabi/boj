l=[0]+[i for i in range(1,46) for j in range(i)]
a,b=map(int,input().split())
print(sum(l[a:b+1]))