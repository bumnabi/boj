#1181 단어정렬, 실버5

n=int(input())
s=[[] for _ in range(51)]

for i in range(n):
    t=input()

    if t not in s[len(t)]:
        s[len(t)].append(t)

for i in s:
    i.sort()
    for j in i:
        print(j)