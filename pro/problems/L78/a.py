import zipfile, random, os

def solve(k, prices):
    """买卖股票的最佳时机 IV - 最多k次交易"""
    if len(prices) < 2 or k == 0:
        return 0
    
    # 如果k >= n//2，相当于可以进行无限次交易
    if k >= len(prices) // 2:
        total_profit = 0
        for i in range(1, len(prices)):
            if prices[i] > prices[i-1]:
                total_profit += prices[i] - prices[i-1]
        return total_profit
    
    # dp[i][j][0/1] 表示第i天，进行了j次交易，是否持有股票的最大利润
    # 使用滚动数组优化空间
    buy = [-float('inf')] * (k + 1)
    sell = [0] * (k + 1)
    
    for price in prices:
        for j in range(1, k + 1):
            buy[j] = max(buy[j], sell[j-1] - price)
            sell[j] = max(sell[j], buy[j] + price)
    
    return sell[k]

def generate_random_prices(max_n=50):
    """生成随机价格序列"""
    n = random.randint(1, max_n)
    prices = [random.randint(1, 100)]
    for _ in range(n - 1):
        change = random.randint(-20, 20)
        new_price = prices[-1] + change
        if new_price < 1:
            new_price = 1
        prices.append(new_price)
    
    return prices

current_dir = os.path.dirname(os.path.abspath(__file__))
zip_path = os.path.join(current_dir, 'data.zip')

with zipfile.ZipFile(zip_path, 'w') as zf:
    for i in range(1, 6):
        if i == 1:
            # 样例1
            n, k = 6, 2
            prices = [3, 2, 6, 5, 0, 3]
        elif i == 2:
            # 样例2
            n, k = 3, 2
            prices = [2, 4, 1]
        elif i == 3:
            # 样例3
            n, k = 4, 2
            prices = [3, 2, 6, 5]
        else:
            # 随机生成
            prices = generate_random_prices(100)
            k = random.randint(1, min(50, len(prices) // 2 + 1))
        
        result = solve(k, prices)
        
        in_data = f"{len(prices)} {k}\n"
        in_data += " ".join(map(str, prices)) + "\n"
        
        out_data = f"{result}\n"
        
        zf.writestr(f"{i}.in", in_data)
        zf.writestr(f"{i}.out", out_data)

print(f"✅ 成功生成数据包至: {zip_path}")