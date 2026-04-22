month=[31,28,31,30,31,30,31,31,30,31,30,31]
days,m=map(int,input().split())
for i in range(m-1): 
    days+=month[i]

names=["Sunday","Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"]
idx=(days+3)%7
print(names[idx])