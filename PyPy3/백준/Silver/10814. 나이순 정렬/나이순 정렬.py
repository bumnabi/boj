arr=[]
for i in range(int(input())):
    a,b= input().split() 
    arr.append([int(a),i,b])
arr.sort()

for row in arr:
    print(row[0],row[2])