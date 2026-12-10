from collections import deque

class Queue:
    def __init__(self, indices):
        self.pending=deque(indices)
        self.present=set(self.pending)

    def push(self,index):
        if index not in self.present:
            self.pending.append(index)
            self.present.add(index)

    def pop(self):
        index=self.pending.popleft()
        self.present.remove(index)
        return index

    def __bool__(self):
        return bool(self.pending)
