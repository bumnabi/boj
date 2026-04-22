n=int(input())
move=list(map(int,input().split()))
students=[]

for i in range(n):
    students.insert(i-move[i], i+1)

print(*students)