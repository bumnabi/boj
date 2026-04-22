people = int(input())
seat = input()
cupholder = seat.count('S') + seat.count('LL')+1
print(min(people,cupholder))
