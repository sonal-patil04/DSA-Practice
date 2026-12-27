class Stack:
    def __init__(self):
        self.stack=[]
# Visit a new website using push().
    def push(self,website):
        self.stack.append(website)
        print(website, "Website added ")

# Go back to the previous website using pop().
    def pop(self):
        if self.is_empty():
            print("Stack underflow")
        else:
            print("\nStack deleted : ", self.stack.pop())

# Display the current website using peek().
    def peek(self):
        if self.is_empty():
            print("Stack underflow")
        else:
            print("\nLatest website : ", self.stack[-1])


# Check whether the history is empty using is_empty().
    def is_empty(self):
        return len(self.stack)==0


# Display all visited websites using display().
    def display(self):
        if self.is_empty():
            print("Stack underflow")
        else:
            print("\nStack in proper sqquence")
            for website in reversed(self.stack):
                print(website)


# Count the total number of websites in history using count().
    def count(self):
        if self.is_empty():
            print("Stack underflow")
        else:
            print("\nCount of website : ", len(self.stack))

s=Stack()

s.push("Google")
s.push("YouTube")

s.display()

s.pop()

s.peek()

s.count()





