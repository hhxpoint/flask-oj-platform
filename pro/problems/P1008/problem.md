### 题目描述
定义函数：
$$f(x,y) = \begin{cases} x + \text{popcount}(x) & y=1 \\ f(x + \text{popcount}(x), y-1) & y > 1 \end{cases}$$
其中 $\text{popcount}(x)$ 表示 $x$ 的二进制中 $1$ 的个数。

给定 $a, b$，求 $f(a, b)$。本题数据范围更大。

### 输入格式
第一行一个整数 $T(1 \le T \le 5 \times 10^5)$ 表示数据组数。
接下来 $T$ 行，每行两个整数 $a, b (1 \le a, b \le 10^6)$。

### 输出格式
共 $T$ 行，每行一个整数表示 $f(a, b)$ 的值。

### 样例
**输入**
```text
3
2 1
3 2
4 3
```
**输出**
```text
3
7
10
```