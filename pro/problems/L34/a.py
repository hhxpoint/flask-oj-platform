import zipfile, random, os
import heapq

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

def solve(lists):
    """合并 K 个升序链表 - 最小堆"""
    if not lists:
        return None
    
    # 创建最小堆
    heap = []
    
    # 将每个链表的头节点加入堆
    for i, head in enumerate(lists):
        if head:
            heapq.heappush(heap, (head.val, i, head))
    
    dummy = ListNode(0)
    current = dummy
    
    while heap:
        val, idx, node = heapq.heappop(heap)
        current.next = node
        current = current.next
        
        if node.next:
            heapq.heappush(heap, (node.next.val, idx, node.next))
    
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
            lists_data = [[1, 4], [1, 3, 4], [2, 6]]
        elif i == 2:
            # 样例2: 空数组
            lists_data = []
        elif i == 3:
            # 样例3: 包含空链表
            lists_data = [[]]
        else:
            # 随机生成
            k = random.randint(0, 5)
            lists_data = []
            for _ in range(k):
                n = random.randint(0, 10)
                if n == 0:
                    lists_data.append([])
                else:
                    lists_data.append(generate_sorted_list(n))
        
        # 创建链表数组
        lists = []
        for values in lists_data:
            lists.append(create_linked_list(values))
        
        merged_head = solve(lists)
        result_values = linked_list_to_list(merged_head)
        
        in_data = f"{len(lists_data)}\n"
        for values in lists_data:
            if values:
                in_data += f"{len(values)} " + " ".join(map(str, values)) + "\n"
            else:
                in_data += "0\n"
        
        if result_values:
            out_data = " ".join(map(str, result_values)) + "\n"
        else:
            out_data = "\n"
        
        zf.writestr(f"{i}.in", in_data)
        zf.writestr(f"{i}.out", out_data)

print(f"✅ 成功生成数据包至: {zip_path}")