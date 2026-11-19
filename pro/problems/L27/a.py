import zipfile, random, os

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

def solve(list1, list2):
    """合并两个有序链表"""
    dummy = ListNode(0)
    current = dummy
    
    while list1 and list2:
        if list1.val <= list2.val:
            current.next = list1
            list1 = list1.next
        else:
            current.next = list2
            list2 = list2.next
        current = current.next
    
    # 连接剩余部分
    current.next = list1 if list1 else list2
    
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

def generate_sorted_list(n):
    """生成升序列表"""
    if n == 0:
        return []
    values = []
    current = random.randint(-100, 50)
    for _ in range(n):
        values.append(current)
        current += random.randint(0, 10)
    return values

current_dir = os.path.dirname(os.path.abspath(__file__))
zip_path = os.path.join(current_dir, 'data.zip')

with zipfile.ZipFile(zip_path, 'w') as zf:
    for i in range(1, 6):
        if i == 1:
            # 样例1
            list1_values = [1, 2, 4]
            list2_values = [1, 3, 4]
        elif i == 2:
            # 样例2: 两个空链表
            list1_values = []
            list2_values = []
        elif i == 3:
            # 样例3: 一个空链表
            list1_values = []
            list2_values = [0]
        else:
            # 随机生成
            m = random.randint(0, 10)
            n = random.randint(0, 10)
            list1_values = generate_sorted_list(m)
            list2_values = generate_sorted_list(n)
        
        list1 = create_linked_list(list1_values)
        list2 = create_linked_list(list2_values)
        merged = solve(list1, list2)
        result = linked_list_to_list(merged)
        
        in_data = f"{len(list1_values)}\n"
        if list1_values:
            in_data += " ".join(map(str, list1_values)) + "\n"
        else:
            in_data += "\n"
        in_data += f"{len(list2_values)}\n"
        if list2_values:
            in_data += " ".join(map(str, list2_values)) + "\n"
        else:
            in_data += "\n"
        
        if result:
            out_data = " ".join(map(str, result)) + "\n"
        else:
            out_data = "\n"
        
        zf.writestr(f"{i}.in", in_data)
        zf.writestr(f"{i}.out", out_data)

print(f"✅ 成功生成数据包至: {zip_path}")