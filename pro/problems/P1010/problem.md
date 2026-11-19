### 题目描述
给定 $t \in \mathbb{R}, x \in \mathbb{N} (0 \le t, x \le 10^9)$。

<!-- 是否存在无限序列 $\{a_i\}_{i=0}^\infty, a_i \in \{0,1\}$，使得：
$$\sum_{i=0}^\infty a_i \lfloor t^i \rfloor = x$$
其中 $\l floor \r floor$ 表示向下取整，特别地， $0^0$ 的结果被视为 $1$。 -->

是否存在无限序列 {$a_{i}$}(i从0到无穷) (其中 $a_{i}$ ∈{0,1})，使得  $ \sum_{i=0}^ \infty a_i \lfloor t^i \rfloor = x $  



其中 $\lfloor \cdot \rfloor$ 表示**向下取整**（例如 $\lfloor 1.0 \rfloor = 1$，$\lfloor 2.99 \rfloor = 2$）；特别地，在本题中 $0^0$ 的结果被视为 $1$。

### 输入格式
第一行一个整数 $T(1 \le T \le 10^4)$ 表示数据组数。
接下来 $T$ 行，每行两个数字 $t, x (0 \le t, x \le 10^9)$，其中 $t$ 为保留四位小数的浮点数，$x$ 为整数。

### 输出格式
共 $T$ 行，对于每组数据，若存在满足条件的无限序列，输出 `Yes`，否则输出 `No`。

### 样例
**输入**
```text
5
2.0000 3
3.2000 4
0.0000 0
0.5000 1
0.9999 1000000000
```

**输出**
```text
Yes
No
Yes
Yes
No
```