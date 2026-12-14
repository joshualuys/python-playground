class BrowserHistory:
    def __init__(self):
        self.back_stack = []
        self.forward_stack = []
        self.current_page = "Home"

    def visit(self, page):
        # TODO
        self.back_stack.append(self.current_page)
        self.forward_stack.clear()
        self.current_page = page

    def back(self):
        # TODO
        if not self.back_stack:
            return False
        self.forward_stack.append(self.current_page)
        self.current_page = self.back_stack.pop()
        return True
        

    def forward(self):
        # TODO
        if not self.forward_stack:
            return False
        self.back_stack.append(self.current_page)
        self.current_page = self.forward_stack.pop()
        return True

history = BrowserHistory()
print(history.current_page)
history.visit("Google")
print(history.current_page)
history.visit("YouTube")
print(history.current_page)
history.back()
print(history.current_page)
history.forward()
print(history.current_page)