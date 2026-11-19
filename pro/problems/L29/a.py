import zipfile, random, os

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

def solve(head, n):
    """删除链表的倒数第N个结点 - 双指针法"""
    dummy = ListNode(0)
    dummy.next = head
    
    first = dummy
    second = dummy
    
    # 让first先走n+1步
    for _ in range(n + 1):
        first = first.next
    
    # 同时移动first和second
    while first:
        first = first.next
        second = second.next
    
    # 删除倒数第n个结点
    second.next = second.next.next
    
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
            n = 2
        elif i == 2:
            # 样例2: 删除唯一节点
            values = [1]
            n = 1
        elif i == 3:
            # 样例3: 删除最后一个节点
            values = [1, 2]
            n = 1
        else:
            # 随机生成
            m = random.randint(1, 20)
            values = [random.randint(0, 100) for _ in range(m)]
            n = random.randint(1, m)
        
        head = create_linked_list(values)
        result_head = solve(head, n)
        result_values = linked_list_to_list(result_head)
        
        in_data = f"{len(values)}\n"
        in_data += " ".join(map(str, values)) + "\n"
        in_data += f"{n}\n"
        
        if result_values:
            out_data = " ".join(map(str, result_values)) + "\n"
        else:
            out_data = "\n"
        
        zf.writestr(f"{i}.in", in_data)
        zf.writestr(f"{i}.out", out_data)

print(f"✅ 成功生成数据包至: {zip_path}")