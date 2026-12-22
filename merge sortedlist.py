
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def mergeTwoLists(self, list1, list2):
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

        current.next = list1 if list1 else list2

        return dummy.next


# Convert Python list into linked list
def createLinkedList(values):
    dummy = ListNode()
    current = dummy

    for value in values:
        current.next = ListNode(value)
        current = current.next

    return dummy.next


# Print linked list
def printLinkedList(head):
    result = []

    while head:
        result.append(head.val)
        head = head.next

    print(result)


# Main program
list1 = [1, 2, 4]
list2 = [1, 3, 4]

l1 = createLinkedList(list1)
l2 = createLinkedList(list2)

solution = Solution()
merged = solution.mergeTwoLists(l1, l2)

print("Merged Sorted List:", end=" ")
printLinkedList(merged)
