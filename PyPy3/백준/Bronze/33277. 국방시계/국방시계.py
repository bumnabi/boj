N,M=map(int,input().split())
t=int((M/N)*24*60)
h=t//60
m=t%60
print(f'{h:>02}:{m:>02}')