import sys 
read=sys.stdin.readline
write=sys.stdout.write

for _ in range(int(read())):
    a,b=map(int,read().split())
    write(str(a+b)+'\n')