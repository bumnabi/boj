#1. 피연산자는 그대로 출력합니다.
#2. 여는 괄호는 스택에 추가
#3. 닫는 괄호가 나오면 여는 괄호가 나올 때까지 꺼내서 출력합니다.
#4. stack의 top이 자신보다 우선순위가 낮은 연산자를 만날 때까지 pop 하고 자신을 담습니다.
#   +- 이면  stack의 top의 +-*/ 모두 pop 그 이후에 스택에 추가
#   */ 이면  stack의 top의 */ 모두 pop 그 이후에 스택에 추가
#5. 마지막에 도착하면 스택에서 차례로 꺼내서 출력합니다.

def prt(d):
    print(d,end='')

s=input()
stack=[]
for a in s:
    #1. 피연산자는 그대로 출력합니다.
    if a.isalpha():
        prt(a)
    #2. 여는 괄호는 스택에 추가
    elif a=='(':
        stack.append('(')
    #3. 닫는 괄호가 나오면 여는 괄호가 나올 때까지 POP 및 출력
    elif a==')':
        while stack:
            b=stack.pop()
            if b=='(':
                break 
            else:
                prt(b)
    #4. stack의 top이 자신보다 우선순위가 낮은 연산자를 만날 때까지 pop 하고 자신을 담습니다.
    #   */ 이면  stack의 top의 */ 모두 pop 그 이후에 스택에 추가
    elif a in '*/':
        while stack:
            if stack[-1] in '*/':
                prt(stack.pop())
            else:
                break
        stack.append(a)
    #   +- 이면  stack의 top의 +-*/ 모두 pop 그 이후에 스택에 추가
    elif a in '+-':
        while stack:
            if stack[-1] in '+-*/':
                prt(stack.pop())
            else:
                break
        stack.append(a)        

#5. 마지막에 도착하면 스택에서 차례로 꺼내서 출력합니다.
while stack:
    prt(stack.pop())