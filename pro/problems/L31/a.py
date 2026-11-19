import zipfile, random, os

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

def reverse_k_group(head, k):
    """K个一组翻转链表"""
    def has_k_nodes(start, k):
        """检查从start开始是否有k个节点"""
        current = start
        count = 0
        while current and count < k:
            current = current.next
            count += 1
        return count == k
    
    def reverse_k_nodes(start, k):
        """翻转k个节点，返回新的头和尾"""
        prev = None
        current = start
        for _ in range(k):
            next_temp = current.next
            current.next = prev
            prev = current
            current = next_temp
        return prev, start  # 新头是prev，新尾是原来的start
    
    if not head or k == 1:
        return head
    
    dummy = ListNode(0)
    dummy.next = head
    prev_group_end = dummy
    
    while has_k_nodes(prev_group_end.next, k):
        group_start = prev_group_end.next
        new_head, new_tail = reverse_k_nodes(group_start, k)
        
        prev_group_end.next = new_head
        new_tail.next = group_start.next  # 连接下一组
        
        prev_group_end = new_tail
    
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
            k = 2
        elif i == 2:
            # 样例2
            values = [1, 2, 3, 4, 5, 6, 7, 8]
            k = 3
        elif i == 3:
            # 样例3
            values = [1]
            k = 1
        else:
            # 随机生成
            m = random.randint(1, 20)
            values = [random.randint(0, 100) for _ in range(m)]
            k = random.randint(1, m)
        
        head = create_linked_list(values)
        result_head = reverse_k_group(head, k)
        result_values = linked_list_to_list(result_head)
        
        in_data = f"{len(values)} {k}\n"
        in_data += " ".join(map(str, values)) + "\n"
        
        out_data = " ".join(map(str, result_values)) + "\n"
        
        zf.writestr(f"{i}.in", in_data)
        zf.writestr(f"{i}.out", out_data)

print(f"✅ 成功生成数据包至: {zip_path}")