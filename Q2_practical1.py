# Q2. Traverse and print the node values

def display(self):
    if self.head is None:
        print("List is empty")
        return

    temp = self.head

    while temp is not None:
        print(temp.data, end=" -> ")
        temp = temp.next

    print("None")