# Q3. Insert a node at a specific position

def insert_position(self):
    data = int(input("Enter value: "))
    pos = int(input("Enter position: "))

    if pos < 1:
        print("Invalid position")
        return

    new_node = Node(data)

    if pos == 1:
        new_node.next = self.head
        self.head = new_node
        print("Node inserted")
        return

    temp = self.head

    for i in range(1, pos - 1):
        if temp is None:
            print("Position not found")
            return
        temp = temp.next

    if temp is None:
        print("Position not found")
        return

    new_node.next = temp.next
    temp.next = new_node

    print("Node inserted")