import zipfile, random, os

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

def solve(head):
    """排序链表 - 归并排序"""
    if not head or not head.next:
        return head
    
    # 找中点
    slow = fast = head
    prev = None
    while fast and fast.next:
        prev = slow
        slow = slow.next
        fast = fast.next.next
    
    # 断开链表
    prev.next = None
    
    # 递归排序两部分
    left = solve(head)
    right = solve(slow)
    
    # 合并两个有序链表
    dummy = ListNode(0)
    current = dummy
    
    while left and right:
        if left.val <= right.val:
            current.next = left
            left = left.next
        else:
            current.next = right
            right = right.next
        current = current.next
    
    current.next = left if left else right
    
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
            values = [4, 2, 1, 3]
        elif i == 2:
            # 样例2
            values = [-1, 5, 3, 4, 0]
        elif i == 3:
            # 样例3
            values = []
        else:
            # 随机生成
            n = random.randint(0, 20)
            values = [random.randint(-100, 100) for _ in range(n)]
        
        head = create_linked_list(values)
        sorted_head = solve(head)
        result_values = linked_list_to_list(sorted_head)
        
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