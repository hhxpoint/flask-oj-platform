import zipfile, random, os

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

def solve(l1, l2):
    """两数相加"""
    dummy = ListNode(0)
    current = dummy
    carry = 0
    
    while l1 or l2 or carry:
        val1 = l1.val if l1 else 0
        val2 = l2.val if l2 else 0
        
        total = val1 + val2 + carry
        carry = total // 10
        digit = total % 10
        
        current.next = ListNode(digit)
        current = current.next
        
        if l1:
            l1 = l1.next
        if l2:
            l2 = l2.next
    
    return dummy.next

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

def linked_list_to_list(head):
    """将链表转换为列表"""
    result = []
    current = head
    while current:
        result.append(current.val)
        current = current.next
    return result

def generate_number_digits(length):
    """生成数字的各位（逆序存储）"""
    if length == 1:
        return [random.randint(0, 9)]
    else:
        digits = [random.randint(1, 9)]  # 首位不能为0
        digits.extend([random.randint(0, 9) for _ in range(length - 1)])
        return digits[::-1]  # 逆序存储

current_dir = os.path.dirname(os.path.abspath(__file__))
zip_path = os.path.join(current_dir, 'data.zip')

with zipfile.ZipFile(zip_path, 'w') as zf:
    for i in range(1, 6):
        if i == 1:
            # 样例1
            l1_values = [2, 4, 3]
            l2_values = [5, 6, 4]
        elif i == 2:
            # 样例2: 0 + 0
            l1_values = [0]
            l2_values = [0]
        elif i == 3:
            # 样例3: 大数相加
            l1_values = [9, 9, 9, 9, 9, 9, 9, 9, 9]
            l2_values = [9]
        else:
            # 随机生成
            m = random.randint(1, 20)
            n = random.randint(1, 20)
            l1_values = [random.randint(0, 9) for _ in range(m)]
            l2_values = [random.randint(0, 9) for _ in range(n)]
            # 确保不是全0（除非长度为1）
            if m > 1 and all(x == 0 for x in l1_values):
                l1_values[0] = random.randint(1, 9)
            if n > 1 and all(x == 0 for x in l2_values):
                l2_values[0] = random.randint(1, 9)
        
        l1 = create_linked_list(l1_values)
        l2 = create_linked_list(l2_values)
        result = solve(l1, l2)
        result_values = linked_list_to_list(result)
        
        in_data = f"{len(l1_values)}\n"
        in_data += " ".join(map(str, l1_values)) + "\n"
        in_data += f"{len(l2_values)}\n"
        in_data += " ".join(map(str, l2_values)) + "\n"
        
        out_data = " ".join(map(str, result_values)) + "\n"
        
        zf.writestr(f"{i}.in", in_data)
        zf.writestr(f"{i}.out", out_data)

print(f"✅ 成功生成数据包至: {zip_path}")