class Node:
    def __init__(self, value):
        self.data = value
        self.next = None

class SLL:
    def __init__(self):
        self.head = None

    def append(self, new_node):
        if self.head == None:
            self.head = new_node

        else:
            temp = self.head

            while temp.next:    
                temp = temp.next

            temp.next = new_node

    def insert(self, new_node, pos):
        if pos<1:
            print("Invalid position")
            return

        if pos ==1:
            new_node.next = self.head
            self.head = new_node

        else:
            p = 1
            temp = self.head

            while p < pos-1 and temp:
                temp = temp.next
                p+=1

            if temp == None:
                print("Invalid position")
                return

            new_node.next = temp.next
            temp.next = new_node

    def display(self):
        temp = self.head

        while temp:
            print(temp.data, end ="-->")
            temp=temp.next
        print("None")


list1 = SLL()
n1=Node(10)
n2=Node(20)
n3=Node(30)

list1.head = n1
n1.next = n2
n2.next = n3

list1.display()