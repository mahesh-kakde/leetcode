list1_1, list1_2 = [1,2,4], [1,3,4]
list2_1, list2_2 = [], []
list3_1, list3_2 = [], [0]

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

def build_list(arr):
    if not arr:
        return None

    head = ListNode(arr[0])
    curr = head

    for val in arr[1:]:
        curr.next = ListNode(val)
        curr = curr.next

    return head

def get_list(head):
    ans = []
    curr = head

    while curr:
        ans.append(curr.val)
        curr = curr.next

    return ans

def sol(list1, list2):
    dummy = ListNode()
    curr = dummy

    while list1 and list2:
        if list1.val < list2.val:
            curr.next = list1
            list1 = list1.next
        else:
            curr.next = list2
            list2 = list2.next

        curr = curr.next

    if list1:
        curr.next = list1
    else:
        curr.next = list2

    return dummy.next

list1_1, list1_2 = build_list(list1_1), build_list(list1_2)
list2_1, list2_2 = build_list(list2_1), build_list(list2_2)
list3_1, list3_2 = build_list(list3_1), build_list(list3_2)

print(get_list(sol(list1_1, list1_2)))
print(get_list(sol(list2_1, list2_2)))
print(get_list(sol(list3_1, list3_2)))