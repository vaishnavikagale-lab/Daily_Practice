class Node:
    def __init__(self, val):
        self.data = val
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    def append(self, new_node):
        if self.head == None:
            self.head = new_node
        else:
            temp = self.head
            while temp.next != None:
                temp = temp.next
            temp.next = new_node

    def traverse(self):
        temp = self.head
        while temp:
            print(temp.data)
            temp = temp.next

    def insert(self, new_node, pos):
        temp = self.head

        if pos == 1:
            new_node.next = self.head
            self.head = new_node
            return

        p = 1
        while p != pos - 1 and temp.next != None:
            temp = temp.next
            p += 1

        new_node.next = temp.next
        temp.next = new_node

    def delete(self):
        temp = self.head

        while temp != None and temp.next != None:
            if temp.next.data < 0:
                temp.next = temp.next.next
                temp = None
            else:
                temp = temp.next

    def print(self):
        temp = self.head
        while temp:
            print(temp.data, end="->")
            temp = temp.next
        print("None")


list = LinkedList()
list.append(Node(10))
list.append(Node(20))
list.append(Node(30))
list.append(Node(-80))

print("Append List:")
list.print()

print("traversing List:")
list.traverse()

list.insert(Node(100), 1)
list.insert(Node(40), 3)

print("Insert at specific position:")
list.print()

list.delete()

print("Delete negative Node:")
list.print()