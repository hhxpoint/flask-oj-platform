import zipfile, random, os

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

def solve(head, left, right):
    """反转链表 II"""
    if not head or left == right:
        return head
    
    dummy = ListNode(0)
    dummy.next = head
    prev = dummy
    
    # 找到left位置的前一个节点
    for _ in range(left - 1):
        prev = prev.next
    
    # 反转从left到right的部分
    current = prev.next
    for _ in range(right - left):
        next_node = current.next
        current.next = next_node.next
        next_node.next = prev.next
        prev.next = next_node
    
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

current_dir = os.path.dirname(os.path.abspath(__file__))
zip_path = os.path.join(current_dir, 'data.zip')

with zipfile.ZipFile(zip_path, 'w') as zf:
    for i in range(1, 6):
        if i == 1:
            # 样例1
            values = [1, 2, 3, 4, 5]
            left, right = 2, 4
        elif i == 2:
            # 样例2
            values = [5]
            left, right = 1, 1
        elif i == 3:
            # 样例3
            values = [1, 2, 3]
            left, right = 1, 3
        else:
            # 随机生成
            m = random.randint(1, 20)
            values = [random.randint(1, 100) for _ in range(m)]
            left = random.randint(1, m)
            right = random.randint(left, m)
        
        head = create_linked_list(values)
        result_head = solve(head, left, right)
        result_values = linked_list_to_list(result_head)
        
        in_data = f"{len(values)}\n"
        in_data += " ".join(map(str, values)) + "\n"
        in_data += f"{left} {right}\n"
        
        out_data = " ".join(map(str, result_values)) + "\n"
        
        zf.writestr(f"{i}.in", in_data)
        zf.writestr(f"{i}.out", out_data)

print(f"✅ 成功生成数据包至: {zip_path}")