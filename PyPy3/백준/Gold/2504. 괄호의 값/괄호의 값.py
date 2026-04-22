s=input()
stack=[]

def stack_append(x):
    if stack and isinstance(stack[-1], int):
        x+=stack.pop()
    stack.append(x)
num=''
for c in s:
    if c.isdigit():
        num+=c
        continue

    if num!='':
        stack.append(int(num))
        num=''
    
    if c == ')':
        if stack and stack[-1]=='(':
            stack.pop()
            stack_append(2)
        elif len(stack)>=2 and isinstance(stack[-1], int) and stack[-2]=='(':
            x=stack.pop()*2
            stack.pop()
            stack_append(x)
        else:
            stack.append(c)
    elif c == ']':
        if stack and stack[-1]=='[':
            stack.pop()
            stack_append(3)
        elif len(stack)>=2 and isinstance(stack[-1], int) and stack[-2]=='[':
            x=stack.pop()*3
            stack.pop()
            stack_append(x)
        else:
            stack.append(c)
    else:
        stack.append(c)

    # print(c,stack)

print( stack[0] if len(stack)==1 and isinstance(stack[0],int) else 0 )