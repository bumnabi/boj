import sys
input=sys.stdin.readline

dic=set()
for i in range(int(input())):
    name,case=input().split()
    if case=='enter':
        dic.add(name)
    else:
        dic.remove(name)

for name in sorted(list(dic),reverse=True):
    print(name)