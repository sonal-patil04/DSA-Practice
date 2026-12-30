# Stack
# A railway reservation system maintains recently booked tickets using a stack. The latest booking is cancelled first.
# Requirements:
# 1.	Push a ticket ID whenever a ticket is booked.
# 2.	Display all booked ticket IDs.
# 3.	Cancel the most recently booked ticket.
# 4.	Display the cancelled ticket ID.
# 5.	Search for a particular ticket ID.
# 6.	Display the total number of booked tickets.

class Stack:
    def __init__(self):
        self.stack = []

    def push(self, ticket_id):
        self.stack.append(ticket_id)
        print(ticket_id)


    def is_empty(self):
        return len(self.stack) == 0

    def pop(self):
        if self.is_empty():
            print("Stack undeflow")
        else:
            cancelled_id = self.stack.pop()
            print("cancelled ticket id is: ", cancelled_id)

    def display(self):
        if self.is_empty():
            print("Stack undeflow")
        else:
            print("ticket ID of all tickets in stack")
            for ticket_id in reversed(self.stack):
                print(ticket_id)

    def peek(self):
        if self.is_empty():
            print("Stack undeflow")
        else:
            lst_tkt_id = self.stack[-1]
            print("recently booked ticket id is : ", lst_tkt_id)

    def search(self, key):
        if self.is_empty():
            print("Stack undeflow")
        else:
            if key in self.stack:
                print("Key is found")
            else:
                print("key is not found")

    def count(self):
        cnt = len(self.stack)
        print("count of all booked tickets :", cnt)



s = Stack()

s.push(10)
s.push(20)
s.push(30)
s.push(40)

s.display()

s.pop()

s.count()

s.peek()

s.search(100)





# Linked List
# A supermarket maintains product information using a singly linked list. Each node contains Product ID, Product Name, Quantity, and Price.
# Requirements:
# 1.	Add a new product.
# 2.	Search for a product using Product ID.
# 3.	Update product quantity.
# 4.	Delete a product that is discontinued.
# 5.	Display all products.
# 6.	Find the product with the highest price.
# 7.	Display products whose quantity is below a specified limit.
