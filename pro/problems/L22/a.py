import zipfile, random, os

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

def solve(headA, headB):
    """相交链表 - 双指针法"""
    if not headA or not headB:
        return None
    
    pa, pb = headA, headB
    
    while pa != pb:
        pa = pa.next if pa else headB
        pb = pb.next if pb else headA
    
    return pa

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

def find_intersection_node(headA, headB, skipA, skipB, common_values):
    """找到相交节点"""
    if not common_values:  # 不相交
        return None
    
    # 找到链表A的相交点
    currentA = headA
    for _ in range(skipA):
        if currentA:
            currentA = currentA.next
    
    # 找到链表B的相交点  
    currentB = headB
    for _ in range(skipB):
        if currentB:
            currentB = currentB.next
    
    # 如果两个都到达了相交部分，它们应该指向同一个节点
    return currentA if currentA == currentB else None

current_dir = os.path.dirname(os.path.abspath(__file__))
zip_path = os.path.join(current_dir, 'data.zip')

with zipfile.ZipFile(zip_path, 'w') as zf:
    for i in range(1, 6):
        if i == 1:
            # 样例1: 相交
            listA = [4, 1, 8, 4]
            listB = [5, 6, 1, 8, 4]
            skipA, skipB = 2, 3
            common_start = 2  # 从索引2开始相交
        elif i == 2:
            # 样例2: 在头节点相交
            listA = [2, 6]
            listB = [1, 5, 6]
            skipA, skipB = 0, 1
            common_start = 0
        elif i == 3:
            # 样例3: 不相交
            listA = [1]
            listB = [2]
            skipA, skipB = 1, 1
            common_start = -1
        else:
            # 随机生成
            if random.random() < 0.7:  # 70%概率相交
                # 生成公共部分
                common_len = random.randint(1, 5)
                common_values = [random.randint(1, 100) for _ in range(common_len)]
                
                # 生成A的独有部分
                a_unique_len = random.randint(0, 5)
                a_unique = [random.randint(1, 100) for _ in range(a_unique_len)]
                listA = a_unique + common_values
                
                # 生成B的独有部分
                b_unique_len = random.randint(0, 5)
                b_unique = [random.randint(1, 100) for _ in range(b_unique_len)]
                listB = b_unique + common_values
                
                skipA = a_unique_len
                skipB = b_unique_len
                common_start = a_unique_len
            else:  # 不相交
                listA = [random.randint(1, 100) for _ in range(random.randint(1, 6))]
                listB = [random.randint(1, 100) for _ in range(random.randint(1, 6))]
                skipA = len(listA)
                skipB = len(listB)
                common_start = -1
        
        # 创建链表
        headA = create_linked_list(listA)
        headB = create_linked_list(listB)
        
        # 处理相交情况 - 需要让两个链表在相同节点相交
        if common_start >= 0 and common_start < len(listA):
            # 找到公共节点
            common_node = None
            current = headA
            for idx in range(len(listA)):
                if idx == common_start:
                    common_node = current
                    break
                if current:
                    current = current.next
            
            # 让链表B也指向这个公共节点
            if common_node and skipB < len(listB):
                current_b = headB
                for idx in range(skipB - 1):
                    if current_b:
                        current_b = current_b.next
                if current_b:
                    current_b.next = common_node
        
        # 求解
        intersection = solve(headA, headB)
        result = intersection.val if intersection else -1
        
        # 输入格式
        in_data = f"{len(listA)} {len(listB)} {skipA}\n"
        in_data += " ".join(map(str, listA)) + "\n"
        in_data += f"{skipB}\n"
        in_data += " ".join(map(str, listB)) + "\n"
        
        out_data = f"{result}\n"
        
        zf.writestr(f"{i}.in", in_data)
        zf.writestr(f"{i}.out", out_data)

print(f"✅ 成功生成数据包至: {zip_path}")