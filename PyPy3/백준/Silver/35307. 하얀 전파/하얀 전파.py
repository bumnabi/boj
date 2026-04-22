import sys

def solve():
    # 입력 속도 최적화
    input_data = sys.stdin.read().split()
    if not input_data:
        return
    
    T_cases = int(input_data[0])
    idx = 1
    results = []
    
    for _ in range(T_cases):
        N, M, L, R, U, D = map(int, input_data[idx:idx+6])
        idx += 6
        
        # 1. 최대 하얀 칸의 개수 (W_max)
        width = M if (L > 0 or R > 0) else 1
        height = N if (U > 0 or D > 0) else 1
        w_max = width * height
        
        # 2. 최소 시간 계산 (T_min)
        
        # [가로 시간 계산]
        if M == 1 or (L == 0 and R == 0):
            t_h = 0
        elif L == 0:
            t_h = (M - 1 + R - 1) // R
        elif R == 0:
            t_h = (M - 1 + L - 1) // L
        else:
            # L과 R 양쪽으로 퍼질 수 있을 때 최적의 위치를 잡는 경우의 시간
            t_h = (M - 1 + L + R - 1) // (L + R)
            
        # [세로 시간 계산]
        if N == 1 or (U == 0 and D == 0):
            t_v = 0
        elif U == 0:
            t_v = (N - 1 + D - 1) // D
        elif D == 0:
            t_v = (N - 1 + U - 1) // U
        else:
            # U와 D 양쪽으로 퍼질 수 있을 때 최적의 위치를 잡는 경우의 시간
            t_v = (N - 1 + U + D - 1) // (U + D)
            
        # 가로 시간과 세로 시간을 더한 것이 최종 최소 시간!
        t_min = t_h + t_v
        
        results.append(f"{w_max} {t_min}")
        
    # 결과 일괄 출력
    sys.stdout.write("\n".join(results) + "\n")

if __name__ == "__main__":
    solve()