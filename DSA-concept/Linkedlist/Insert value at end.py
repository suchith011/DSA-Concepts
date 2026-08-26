class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
        
def display(head):
    temp = head
    while temp:
        print(temp.data, end=" -> ")
        temp = temp.next
    print("None")

def insert_end(head, data):
    new_node = Node(data)

    if head is None:
        return new_node

    temp = head

    while temp.next:
        temp = temp.next

    temp.next = new_node

    return head

head = Node(10)
head.next = Node(20)

print("Before value insertion")
display(head)

# Insert 50 at end
head = insert_end(head, 50)

print("After value insertion")
display(head)


