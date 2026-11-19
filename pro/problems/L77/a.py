import zipfile, random, os

def solve(prices):
    """买卖股票的最佳时机 III - 最多两次交易"""
    if len(prices) < 2:
        return 0
    
    # buy1: 第一次买入后的最大利润（负值）
    # sell1: 第一次卖出后的最大利润
    # buy2: 第二次买入后的最大利润
    # sell2: 第二次卖出后的最大利润
    buy1 = -prices[0]
    sell1 = 0
    buy2 = -prices[0]
    sell2 = 0
    
    for i in range(1, len(prices)):
        buy1 = max(buy1, -prices[i])
        sell1 = max(sell1, buy1 + prices[i])
        buy2 = max(buy2, sell1 - prices[i])
        sell2 = max(sell2, buy2 + prices[i])
    
    return sell2

def generate_random_prices(max_n=100):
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
            prices = [3, 3, 5, 0, 0, 3, 1, 4]
        elif i == 2:
            # 样例2
            prices = [1, 2, 3, 4, 5]
        elif i == 3:
            # 样例3
            prices = [7, 6, 4, 3]
        else:
            # 随机生成
            prices = generate_random_prices(200)
        
        result = solve(prices)
        
        in_data = f"{len(prices)}\n"
        in_data += " ".join(map(str, prices)) + "\n"
        
        out_data = f"{result}\n"
        
        zf.writestr(f"{i}.in", in_data)
        zf.writestr(f"{i}.out", out_data)

print(f"✅ 成功生成数据包至: {zip_path}")