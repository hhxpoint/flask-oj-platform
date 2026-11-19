import zipfile, random, os

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

def solve(head):
    """环形链表 II - 快慢指针找入环点"""
    if not head or not head.next:
        return None
    
    # 第一阶段：检测是否有环
    slow = fast = head
    has_cycle = False
    
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
        if slow == fast:
            has_cycle = True
            break
    
    if not has_cycle:
        return None
    
    # 第二阶段：找入环点
    ptr1 = head
    ptr2 = slow
    
    while ptr1 != ptr2:
        ptr1 = ptr1.next
        ptr2 = ptr2.next
    
    return ptr1

def create_cyclic_linked_list(values, pos):
    """根据值列表和pos创建可能带环的链表"""
    if not values:
        return None
    
    nodes = [ListNode(val) for val in values]
    
    for i in range(len(nodes) - 1):
        nodes[i].next = nodes[i + 1]
    
    if pos >= 0:
        nodes[-1].next = nodes[pos]
    
    return nodes[0]

current_dir = os.path.dirname(os.path.abspath(__file__))
zip_path = os.path.join(current_dir, 'data.zip')

with zipfile.ZipFile(zip_path, 'w') as zf:
    for i in range(1, 6):
        if i == 1:
            # 样例1: 有环
            values = [3, 2, 0, -4]
            pos = 1
        elif i == 2:
            # 样例2: 无环
            values = [1]
            pos = -1
        elif i == 3:
            # 样例3: 自环
            values = [1]
            pos = 0
        else:
            # 随机生成
            n = random.randint(0, 10)
            if n == 0:
                values = []
                pos = -1
            else:
                values = [random.randint(-100, 100) for _ in range(n)]
                if random.random() < 0.5:  # 50%有环
                    pos = random.randint(0, n - 1)
                else:
                    pos = -1
        
        head = create_cyclic_linked_list(values, pos)
        result_node = solve(head)
        result = result_node.val if result_node else -1
        
        in_data = f"{len(values)}\n"
        if values:
            in_data += " ".join(map(str, values)) + "\n"
        else:
            in_data += "\n"
        in_data += f"{pos}\n"
        
        out_data = f"{result}\n"
        
        zf.writestr(f"{i}.in", in_data)
        zf.writestr(f"{i}.out", out_data)

print(f"✅ 成功生成数据包至: {zip_path}")