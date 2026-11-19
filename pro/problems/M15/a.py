import zipfile
import random
from math import comb
import os

def compute_answer(n, s):
    """
    计算席间换位问题的答案
    时间复杂度O(n^2)可以通过n=5000
    """
    MOD = 10**9 + 7
    
    # 获取所有1的位置
    ones_positions = [i for i, ch in enumerate(s) if ch == '1']
    k = len(ones_positions)
    
    if k == 0 or k == n:
        return 0
    
    # 动态规划计算
    # dp[i][j] = 前i个1放在前j个位置的最小距离和
    dp = [[0] * (n + 1) for _ in range(k + 1)]
    
    # 初始化
    for j in range(n + 1):
        dp[0][j] = 0
    
    for i in range(1, k + 1):
        dp[i][i-1] = float('inf')
        for j in range(i, n + 1):
            # 不把第i个1放在位置j
            cost1 = dp[i][j-1]
            # 把第i个1放在位置j
            cost2 = dp[i-1][j-1] + abs(ones_positions[i-1] - (j-1))
            dp[i][j] = min(cost1, cost2)
    
    return dp[k][n] % MOD

def generate_test_case(case_id, n, s, include_sample=False):
    """生成测试用例"""
    input_data = f"{n}\n{s}\n"
    output_data = f"{compute_answer(n, s)}\n"
    return input_data, output_data

def main():
    # 创建zip文件
    current_dir = os.path.dirname(os.path.abspath(__file__))
    zip_path = os.path.join(current_dir, 'data.zip')
    
    with zipfile.ZipFile(zip_path, 'w') as zf:
        # 测试用例1: 样例1
        input_data, output_data = generate_test_case(1, 3, "100", True)
        zf.writestr("1.in", input_data)
        zf.writestr("1.out", output_data)
        
        # 测试用例2: 样例2
        input_data, output_data = generate_test_case(2, 6, "100001", True)
        zf.writestr("2.in", input_data)
        zf.writestr("2.out", output_data)
        
        # 测试用例3: 小规模随机
        random.seed(42)
        n = random.randint(5, 20)
        s = ''.join(random.choices(['0', '1'], k=n))
        input_data, output_data = generate_test_case(3, n, s)
        zf.writestr("3.in", input_data)
        zf.writestr("3.out", output_data)
        
        # 测试用例4: 中等规模
        n = random.randint(100, 200)
        s = ''.join(random.choices(['0', '1'], k=n))
        input_data, output_data = generate_test_case(4, n, s)
        zf.writestr("4.in", input_data)
        zf.writestr("4.out", output_data)
        
        # 测试用例5: 大规模，接近最大值
        n = random.randint(4000, 5000)
        s = ''.join(random.choices(['0', '1'], k=n))
        input_data, output_data = generate_test_case(5, n, s)
        zf.writestr("5.in", input_data)
        zf.writestr("5.out", output_data)
        
        # 测试用例6: 全0
        n = random.randint(100, 500)
        s = '0' * n
        input_data, output_data = generate_test_case(6, n, s)
        zf.writestr("6.in", input_data)
        zf.writestr("6.out", output_data)
        
        # 测试用例7: 全1
        n = random.randint(100, 500)
        s = '1' * n
        input_data, output_data = generate_test_case(7, n, s)
        zf.writestr("7.in", input_data)
        zf.writestr("7.out", output_data)
        
        # 测试用例8: 交替01
        n = random.randint(100, 500)
        s = ''.join(['0' if i % 2 == 0 else '1' for i in range(n)])
        input_data, output_data = generate_test_case(8, n, s)
        zf.writestr("8.in", input_data)
        zf.writestr("8.out", output_data)
        
        # 测试用例9: 只有1个1
        n = random.randint(100, 500)
        pos = random.randint(0, n-1)
        s = '0' * pos + '1' + '0' * (n - pos - 1)
        input_data, output_data = generate_test_case(9, n, s)
        zf.writestr("9.in", input_data)
        zf.writestr("9.out", output_data)
        
        # 测试用例10: 边界情况n=1
        n = 1
        s = random.choice(['0', '1'])
        input_data, output_data = generate_test_case(10, n, s)
        zf.writestr("10.in", input_data)
        zf.writestr("10.out", output_data)
    
    print(f"✅ 成功生成严谨数据包至: {zip_path}")
    print(f"包含10个测试用例，涵盖了各种情况:")
    print("  1. 样例1 (n=3, s='100')")
    print("  2. 样例2 (n=6, s='100001')")
    print("  3. 小规模随机测试")
    print("  4. 中等规模随机测试")
    print("  5. 大规模随机测试(接近5000)")
    print("  6. 全0字符串")
    print("  7. 全1字符串")
    print("  8. 交替01字符串")
    print("  9. 只有一个1的字符串")
    print(" 10. 边界情况n=1")

if __name__ == "__main__":
    main()