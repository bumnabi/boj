#list.insert() 함수 때문에 timeout이 발생하였다. 
#append()만을 사용하여 해결하려고
#커서를 기준으로 좌우 2개의 stack을 두고 구현을 한다. 
#stack_r은 값을 마지막에 뒤집어 준다
stack_l=list(input())
stack_r=[]

for i in range(int(input())):
    cmd=list(input().split())

    c0=cmd[0]
    if c0=='L' and stack_l:
        stack_r.append(stack_l.pop())
    elif c0=='D' and stack_r:
        stack_l.append(stack_r.pop())
    elif c0=='B' and stack_l:
        stack_l.pop()
    elif c0=='P':
        stack_l.append(cmd[1])

ans=stack_l+stack_r[::-1]
print(*ans,sep='')