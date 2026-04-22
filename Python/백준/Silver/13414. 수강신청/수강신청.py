import sys
input=sys.stdin.readline
print=sys.stdout.write

K,L=map(int,input().split())
dic={}

for _ in range(L):
    s=input().strip()
    if s in dic:
        del dic[s]
    dic[s]=1

for i in list(dic.keys())[:K]:
    print(f'{i}\n')