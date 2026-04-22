n,k=map(int,input().split())

students = {'c12':0,'c34_b':0,'c34_g':0,'c56_b':0,'c56_g':0}

for i in range(n):
    s,grade=map(int,input().split())

    if grade in [1,2]:
        students['c12']+=1 
    elif grade in [3,4] and s==1:
        students['c34_b']+=1
    elif grade in [3,4] and s==0:
        students['c34_g']+=1
    elif grade in [5,6] and s==1:
        students['c56_b']+=1
    elif grade in [5,6] and s==0:
        students['c56_g']+=1

ans=0
for v in students.values():
    ans += v // k 
    if v % k != 0:
        ans += 1 

# print(students)
print(ans)