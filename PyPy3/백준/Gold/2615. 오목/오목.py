#브루트포스의 좋은 구현 
def is_valid(x, y):
    return 0 <= x < 19 and 0 <= y < 19

def solve(board):
    move = ((0, 1), (1, 0), (-1, 1), (1, 1))

    for i in range(19):
        for j in range(19):
            if board[i][j] != '0':
                for dx, dy in move:
                    #6목이상 체크 : 반대방향이 [i][j]와 같으면 이미 검사함
                    if is_valid(i-dx, j-dy) and board[i][j] == board[i-dx][j-dy]:
                        continue

                    x, y = i+dx, j+dy
                    for _ in range(4):
                        if not is_valid(x, y) or board[i][j] != board[x][y]:
                            break
                        x, y = x+dx, y+dy
                    else:
                        if not is_valid(x, y) or board[i][j] != board[x][y]:
                            print(board[i][j])
                            print(i+1, j+1)
                            return
    print(0)

solve([input().split() for _ in range(19)])