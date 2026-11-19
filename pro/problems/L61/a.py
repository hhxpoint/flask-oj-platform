import zipfile, random, os

def solve(board, word):
    """单词搜索 - DFS回溯"""
    if not board or not board[0] or not word:
        return False
    
    m, n = len(board), len(board[0])
    
    def dfs(i, j, k):
        if k == len(word):
            return True
        if i < 0 or i >= m or j < 0 or j >= n or board[i][j] != word[k]:
            return False
        
        # 标记为已访问
        temp = board[i][j]
        board[i][j] = '#'
        
        # 四个方向搜索
        found = (dfs(i + 1, j, k + 1) or
                 dfs(i - 1, j, k + 1) or
                 dfs(i, j + 1, k + 1) or
                 dfs(i, j - 1, k + 1))
        
        # 恢复
        board[i][j] = temp
        return found
    
    for i in range(m):
        for j in range(n):
            if dfs(i, j, 0):
                return True
    
    return False

def generate_random_board(max_m=4, max_n=4):
    """生成随机字母网格"""
    m = random.randint(2, max_m)
    n = random.randint(2, max_n)
    board = []
    for _ in range(m):
        row = ''.join(random.choice('abcdefghijklmnopqrstuvwxyz') for _ in range(n))
        board.append(row)
    return board

def extract_word_from_board(board, max_length=8):
    """从网格中提取一个存在的单词"""
    m, n = len(board), len(board[0])
    directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]
    visited = set()
    
    def dfs(i, j, path, length):
        if length == 0:
            return path
        if i < 0 or i >= m or j < 0 or j >= n or (i, j) in visited:
            return None
        
        visited.add((i, j))
        path += board[i][j]
        
        for di, dj in directions:
            result = dfs(i + di, j + dj, path, length - 1)
            if result:
                return result
        
        visited.remove((i, j))
        return None
    
    # 尝试从每个位置开始
    for length in range(min(max_length, m * n), 0, -1):
        for i in range(m):
            for j in range(n):
                visited.clear()
                word = dfs(i, j, "", length)
                if word:
                    return word
    
    return board[0][0]  # 至少返回一个字符

current_dir = os.path.dirname(os.path.abspath(__file__))
zip_path = os.path.join(current_dir, 'data.zip')

with zipfile.ZipFile(zip_path, 'w') as zf:
    for i in range(1, 6):
        if i == 1:
            # 样例1
            board = ["ABCE", "SFCS", "ADEE"]
            word = "ABCCED"
        elif i == 2:
            # 样例2
            board = ["ABCE", "SFCS", "ADEE"]
            word = "SEE"
        elif i == 3:
            # 样例3
            board = ["ABCE", "SFCS", "ADEE"]
            word = "ABCB"
        else:
            # 随机生成
            board = generate_random_board(5, 5)
            if random.random() < 0.5:  # 50%存在
                word = extract_word_from_board(board, 6)
            else:
                word = ''.join(random.choice('xyz') for _ in range(random.randint(3, 8)))
        
        # 创建可修改的副本
        board_copy = [list(row) for row in board]
        result = solve(board_copy, word)
        
        in_data = f"{len(board)} {len(board[0])}\n"
        for row in board:
            in_data += row + "\n"
        in_data += word + "\n"
        
        out_data = "true\n" if result else "false\n"
        
        zf.writestr(f"{i}.in", in_data)
        zf.writestr(f"{i}.out", out_data)

print(f"✅ 成功生成数据包至: {zip_path}")