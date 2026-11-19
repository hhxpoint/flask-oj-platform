import zipfile, random, os

def solve(board):
    """被围绕的区域 - 从边界开始DFS"""
    if not board or not board[0]:
        return
    
    m, n = len(board), len(board[0])
    
    def dfs(i, j):
        if i < 0 or i >= m or j < 0 or j >= n or board[i][j] != 'O':
            return
        board[i][j] = '#'  # 临时标记为安全区域
        dfs(i + 1, j)
        dfs(i - 1, j)
        dfs(i, j + 1)
        dfs(i, j - 1)
    
    # 从边界开始标记所有与边界相连的'O'
    for i in range(m):
        dfs(i, 0)
        dfs(i, n - 1)
    
    for j in range(n):
        dfs(0, j)
        dfs(m - 1, j)
    
    # 将剩余的'O'填充为'X'，将'#'恢复为'O'
    for i in range(m):
        for j in range(n):
            if board[i][j] == 'O':
                board[i][j] = 'X'
            elif board[i][j] == '#':
                board[i][j] = 'O'

def generate_random_board(max_m=10, max_n=10):
    """生成随机棋盘"""
    m = random.randint(1, max_m)
    n = random.randint(1, max_n)
    board = []
    for _ in range(m):
        row = ''.join(random.choice(['X', 'O']) for _ in range(n))
        board.append(row)
    return board

current_dir = os.path.dirname(os.path.abspath(__file__))
zip_path = os.path.join(current_dir, 'data.zip')

with zipfile.ZipFile(zip_path, 'w') as zf:
    for i in range(1, 6):
        if i == 1:
            # 样例1
            board = ["XXXX", "XOOX", "XXOX", "XXXX"]
        elif i == 2:
            # 样例2
            board = ["XXXX", "XOOX", "XXOO", "XXXX"]
        elif i == 3:
            # 样例3
            board = ["O"]
        else:
            # 随机生成
            board = generate_random_board(12, 12)
        
        # 创建可修改的副本
        board_copy = [list(row) for row in board]
        solve(board_copy)
        result_board = [''.join(row) for row in board_copy]
        
        in_data = f"{len(board)} {len(board[0])}\n"
        for row in board:
            in_data += row + "\n"
        
        out_data = ""
        for row in result_board:
            out_data += row + "\n"
        
        zf.writestr(f"{i}.in", in_data)
        zf.writestr(f"{i}.out", out_data)

print(f"✅ 成功生成数据包至: {zip_path}")