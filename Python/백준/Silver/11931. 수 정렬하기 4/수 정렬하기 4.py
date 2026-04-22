import sys
input=sys.stdin.readline
l=[int(input()) for _ in range(int(input()))]
l.sort(reverse=True)
for i in l:print(i)