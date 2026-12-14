class PrintQueue:
    def __init__(self):
        self.queue = []

    def add_job(self, document):
        # TODO
        self.queue.append(document)

    def print_next(self):
        # TODO
        if not self.queue:
            return None
        return self.queue.pop(0)

    def pending_jobs(self):
        # TODO
        return len(self.queue)


printer = PrintQueue()

printer.add_job("Essay.pdf")
printer.add_job("Notes.pdf")
printer.add_job("Assignment.pdf")

print(printer.pending_jobs())  # 3
print(printer.print_next())    # Essay.pdf
print(printer.print_next())    # Notes.pdf
print(printer.pending_jobs())  # 1