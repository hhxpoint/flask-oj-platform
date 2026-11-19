import zipfile, random, os

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

def solve(head):
    """回文链表 - 快慢指针找中点，反转后半部分"""
    if not head or not head.next:
        return True
    
    # 找中点
    slow = fast = head
    while fast.next and fast.next.next:
        slow = slow.next
        fast = fast.next.next
    
    # 反转后半部分
    prev = None
    current = slow.next
    while current:
        next_temp = current.next
        current.next = prev
        prev = current
        current = next_temp
    
    # 比较前半部分和反转后的后半部分
    left = head
    right = prev
    result = True
    while right:
        if left.val != right.val:
            result = False
            break
        left = left.next
        right = right.next
    
    # 恢复链表（可选）
    return result

def create_linked_list(values):
    """根据值列表创建链表"""
    if not values:
        return None
    
    head = ListNode(values[0])
    current = head
    for val in values[1:]:
        current.next = ListNode(val)
        current = current.next
    
    return head

current_dir = os.path.dirname(os.path.abspath(__file__))
zip_path = os.path.join(current_dir, 'data.zip')

with zipfile.ZipFile(zip_path, 'w') as zf:
    for i in range(1, 6):
        if i == 1:
            # 样例1: 回文
            values = [1, 2, 2, 1]
        elif i == 2:
            # 样例2: 回文（奇数长度）
            values = [1, 2, 3, 2, 1]
        elif i == 3:
            # 样例3: 非回文
            values = [1, 2]
        else:
            # 随机生成
            if random.random() < 0.5:  # 50%回文
                n = random.randint(1, 10)
                half = [random.randint(-100, 100) for _ in range((n + 1) // 2)]
                if n % 2 == 0:
                    values = half + half[::-1]
                else:
                    values = half + half[-2::-1]
            else:  # 非回文
                n = random.randint(1, 10)
                values = [random.randint(-100, 100) for _ in range(n)]
                # 确保不是回文
                if values == values[::-1]:
                    if len(values) > 1:
                        values[0] += 1
        
        head = create_linked_list(values)
        result = solve(head)
        
        in_data = f"{len(values)}\n" + " ".join(map(str, values)) + "\n"
        out_data = "true\n" if result else "false\n"
        
        zf.writestr(f"{i}.in", in_data)
        zf.writestr(f"{i}.out", out_data)

print(f"✅ 成功生成数据包至: {zip_path}")