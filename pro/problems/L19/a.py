import zipfile, random, os

def solve(matrix):
    """螺旋矩阵"""
    if not matrix or not matrix[0]:
        return []
    
    m, n = len(matrix), len(matrix[0])
    result = []
    top, bottom, left, right = 0, m - 1, 0, n - 1
    
    while top <= bottom and left <= right:
        # 从左到右
        for j in range(left, right + 1):
            result.append(matrix[top][j])
        top += 1
        
        # 从上到下
        for i in range(top, bottom + 1):
            result.append(matrix[i][right])
        right -= 1
        
        # 从右到左（如果还有行）
        if top <= bottom:
            for j in range(right, left - 1, -1):
                result.append(matrix[bottom][j])
            bottom -= 1
        
        # 从下到上（如果还有列）
        if left <= right:
            for i in range(bottom, top - 1, -1):
                result.append(matrix[i][left])
            left += 1
    
    return result

current_dir = os.path.dirname(os.path.abspath(__file__))
zip_path = os.path.join(current_dir, 'data.zip')

with zipfile.ZipFile(zip_path, 'w') as zf:
    for i in range(1, 6):
        if i == 1:
            # 样例1
            matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
        elif i == 2:
            # 样例2
            matrix = [[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]]
        elif i == 3:
            # 样例3
            matrix = [[1, 2, 3, 4]]
        else:
            # 随机生成
            m = random.randint(1, 10)
            n = random.randint(1, 10)
            matrix = []
            num = 1
            for _ in range(m):
                row = []
                for _ in range(n):
                    row.append(random.randint(-100, 100))
                matrix.append(row)
        
        original_matrix = [row[:] for row in matrix]  # 深拷贝用于输入
        
        result = solve(matrix)
        
        in_data = f"{len(original_matrix)} {len(original_matrix[0])}\n"
        for row in original_matrix:
            in_data += " ".join(map(str, row)) + "\n"
        
        out_data = " ".join(map(str, result)) + "\n"
        
        zf.writestr(f"{i}.in", in_data)
        zf.writestr(f"{i}.out", out_data)

print(f"✅ 成功生成数据包至: {zip_path}")