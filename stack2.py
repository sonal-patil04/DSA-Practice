class BrowserHistory:
    def __init__(self):
        self.stack = []

    def push(self, webpages):
        self.stack.append(webpages)
        print("Webpage added : ", webpages)

    def display(self):
        if self.is_empty():
            print("Stack is empty")
        else:
            for webpages in reversed(self.stack):
                print("all webpages starting from most recent: ", webpages)

    def is_empty(self):
        return len(self.stack)==0

    def pop(self):
        if self.is_empty():
            print("Stack underflow")
        else:
            removed = self.stack.pop()
            print("most recent removed : ", removed)

    def search(self, key):
        if self.is_empty():
            print("Stack is empty")
        else:
            if key in self.stack:
                print("website found")
            else:
                print("website not found")

    def peek(self):
        if self.is_empty():
            print("Stack is empty")
        else:
            print("currently active webpage: ", self.stack[-1])

    def count(self):
        if self.is_empty():
            print("Stack is empty")
        else:
            print("total number of webpages : ",len(self.stack))

    def clear(self):
        if self.is_empty():
            print("Stack is empty")
        else:
            self.stack.clear()
            print("Browser history cleared")

    

s = BrowserHistory()

s.push("www.google.com")
s.push("www.youtube.com")

s.display()

s.pop()

s.search("youtube")

s.peek()

s.count()

s.clear()

s.count()