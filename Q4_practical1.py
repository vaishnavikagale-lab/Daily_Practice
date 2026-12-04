# Q4. Delete the nodes having negative values

def delete_negative(self):
    while self.head is not None and self.head.data < 0:
        self.head = self.head.next

    temp = self.head

    while temp is not None and temp.next is not None:
        if temp.next.data < 0:
            temp.next = temp.next.next
        else:
            temp = temp.next

    print("Negative nodes deleted")