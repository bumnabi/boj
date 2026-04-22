import sys, math

def smupc_calc(expr: str):
    idx = 0
    n = len(expr)
    cur = 0
    op = None
    has_output = False

    while idx < n:
        # 숫자 읽기
        num = 0
        while idx < n and expr[idx].isdigit():
            num = num * 10 + int(expr[idx])
            idx += 1
        
        # 첫 피연산자는 op가 None일 때 초기값
        if op is None:
            cur = num
        else:
            # 기존 cur와 읽은 num, 이전 op로 계산
            if op == 'S':
                cur = cur - num
            elif op == 'M':
                cur = cur * num
            elif op == 'U':
                # C++14 와 동일한 나눗셈
                cur = math.trunc(cur / num)
            elif op == 'P':
                cur = cur + num
        
        # 연산자 읽기
        if idx < n:
            op = expr[idx]
            idx += 1

            if op == 'C':
                # C는 결과 출력
                sys.stdout.write(str(cur) + " ")
                has_output = True
        # 종료 시점
    if not has_output:
        print("NO OUTPUT")

if __name__ == "__main__":
    input = sys.stdin.readline
    N = int(input().strip())
    expr = input().strip()
    smupc_calc(expr)
