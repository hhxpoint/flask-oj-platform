import zipfile, random, os

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

def solve(head):
    """反转链表 - 迭代法"""
    prev = None
    current = head
    
    while current:
        next_temp = current.next
        current.next = prev
        prev = current
        current = next_temp
    
    return prev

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
        elif i == 2:
            # 样例2
            values = [1, 2]
        elif i == 3:
            # 样例3
            values = []
        else:
            # 随机生成
            n = random.randint(0, 20)
            values = [random.randint(-100, 100) for _ in range(n)]
        
        head = create_linked_list(values)
        reversed_head = solve(head)
        result = linked_list_to_list(reversed_head)
        
        if values:
            in_data = f"{len(values)}\n" + " ".join(map(str, values)) + "\n"
        else:
            in_data = "0\n\n"
        
        if result:
            out_data = " ".join(map(str, result)) + "\n"
        else:
            out_data = "\n"
        
        zf.writestr(f"{i}.in", in_data)
        zf.writestr(f"{i}.out", out_data)

print(f"✅ 成功生成数据包至: {zip_path}")