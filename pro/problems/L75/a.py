import zipfile, random, os

def solve(prices):
    """买卖股票的最佳时机 - 一次交易"""
    if len(prices) < 2:
        return 0
    
    min_price = prices[0]
    max_profit = 0
    
    for price in prices[1:]:
        max_profit = max(max_profit, price - min_price)
        min_price = min(min_price, price)
    
    return max_profit

def generate_profitable_prices(max_n=100):
    """生成有利润的价格序列"""
    n = random.randint(2, max_n)
    # 先生成一个递增序列，然后随机打乱但保持至少有一个上升段
    base = [random.randint(1, 100)]
    for _ in range(n - 1):
        base.append(base[-1] + random.randint(-5, 10))
        if base[-1] < 1:
            base[-1] = 1
    
    return base

def generate_unprofitable_prices(max_n=100):
    """生成无利润的价格序列（递减）"""
    n = random.randint(1, max_n)
    start = random.randint(50, 200)
    prices = [start]
    for _ in range(n - 1):
        next_price = prices[-1] - random.randint(1, 10)
        if next_price < 1:
            next_price = 1
        prices.append(next_price)
    
    return prices

current_dir = os.path.dirname(os.path.abspath(__file__))
zip_path = os.path.join(current_dir, 'data.zip')

with zipfile.ZipFile(zip_path, 'w') as zf:
    for i in range(1, 6):
        if i == 1:
            # 样例1
            prices = [7, 1, 5, 3, 6, 4]
        elif i == 2:
            # 样例2
            prices = [7, 6]
        elif i == 3:
            # 样例3
            prices = [1]
        else:
            # 随机生成
            if random.random() < 0.5:  # 50%有利润
                prices = generate_profitable_prices(200)
            else:
                prices = generate_unprofitable_prices(200)
        
        result = solve(prices)
        
        in_data = f"{len(prices)}\n"
        in_data += " ".join(map(str, prices)) + "\n"
        
        out_data = f"{result}\n"
        
        zf.writestr(f"{i}.in", in_data)
        zf.writestr(f"{i}.out", out_data)

print(f"✅ 成功生成数据包至: {zip_path}")