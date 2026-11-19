import zipfile, random, os

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

def solve(head):
    """两两交换链表中的节点 - 迭代法"""
    if not head or not head.next:
        return head
    
    dummy = ListNode(0)
    dummy.next = head
    prev = dummy
    
    while prev.next and prev.next.next:
        # 获取要交换的两个节点
        first = prev.next
        second = prev.next.next
        
        # 交换节点
        prev.next = second
        first.next = second.next
        second.next = first
        
        # 移动prev指针
        prev = first
    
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
            values = [1, 2, 3, 4]
        elif i == 2:
            # 样例2: 空链表
            values = []
        elif i == 3:
            # 样例3: 单个节点
            values = [1]
        else:
            # 随机生成
            m = random.randint(0, 20)
            values = [random.randint(0, 100) for _ in range(m)]
        
        head = create_linked_list(values)
        result_head = solve(head)
        result_values = linked_list_to_list(result_head)
        
        in_data = f"{len(values)}\n"
        if values:
            in_data += " ".join(map(str, values)) + "\n"
        else:
            in_data += "\n"
        
        if result_values:
            out_data = " ".join(map(str, result_values)) + "\n"
        else:
            out_data = "\n"
        
        zf.writestr(f"{i}.in", in_data)
        zf.writestr(f"{i}.out", out_data)

print(f"✅ 成功生成数据包至: {zip_path}")