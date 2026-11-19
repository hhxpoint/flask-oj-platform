import zipfile, random, os

def solve(prices):
    """最佳买卖股票时机含冷冻期"""
    if len(prices) < 2:
        return 0
    
    # hold: 持有股票的最大利润
    # sold: 刚卖出股票的最大利润（处于冷冻期）
    # rest: 不持有股票且不在冷冻期的最大利润
    hold = -prices[0]
    sold = 0
    rest = 0
    
    for i in range(1, len(prices)):
        prev_hold = hold
        prev_sold = sold
        prev_rest = rest
        
        hold = max(prev_hold, prev_rest - prices[i])  # 继续持有或从rest状态买入
        sold = prev_hold + prices[i]                  # 从hold状态卖出
        rest = max(prev_rest, prev_sold)              # 继续rest或从sold状态结束冷冻期
    
    return max(sold, rest)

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
            prices = [1, 2, 3, 0, 2]
        elif i == 2:
            # 样例2
            prices = [1]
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