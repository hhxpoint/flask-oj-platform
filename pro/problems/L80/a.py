import zipfile, random, os

def solve(prices, fee):
    """买卖股票的最佳时机含手续费"""
    if len(prices) < 2:
        return 0
    
    # hold: 持有股票的最大利润
    # cash: 不持有股票的最大利润
    hold = -prices[0]
    cash = 0
    
    for i in range(1, len(prices)):
        hold = max(hold, cash - prices[i])
        cash = max(cash, hold + prices[i] - fee)
    
    return cash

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
            prices = [1, 3, 2, 8, 4, 9]
            fee = 2
        elif i == 2:
            # 样例2
            prices = [1, 3, 7, 5, 10, 3]
            fee = 3
        else:
            # 随机生成
            prices = generate_random_prices(200)
            fee = random.randint(0, 50)
        
        result = solve(prices, fee)
        
        in_data = f"{len(prices)} {fee}\n"
        in_data += " ".join(map(str, prices)) + "\n"
        
        out_data = f"{result}\n"
        
        zf.writestr(f"{i}.in", in_data)
        zf.writestr(f"{i}.out", out_data)

print(f"✅ 成功生成数据包至: {zip_path}")