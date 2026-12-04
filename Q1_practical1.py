# Q1. Create Linked List — append positive and negative numbers

class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    def append(self, data):
        new_node = Node(data)

        if self.head is None:
            self.head = new_node
        else:
            temp = self.head
            while temp.next is not None:
                temp = temp.next
            temp.next = new_node

    def create(self):
        n = int(input("How many nodes? "))

        for i in range(n):
            data = int(input("Enter value: "))
            self.append(data)