m,d=map(int,input().split() )
days=[31,28,31,30,31,30,31,31,30,31,30,31]
weekdays=[ 'SUN','MON','TUE','WED','THU','FRI','SAT']
ans=(sum(days[:m-1]) + d)%7
print(weekdays[ans])