# code a simple iterable class, such as a custom MyRange class, 
# that mimics the behavior of Python's built-in range()
# Step 1: Define the MyRange class with __init__ to store start, stop, and step values.
# Step 2: Implement the __iter__ method, which returns the iterator object. The iterator can be a separate class or the MyRange object itself if it also has a __next__
# Step 3: Implement the __next__ Inside this method, track the current state (the current number), and when the sequence is exhausted, raise a StopIteration exception.

class MyRange:
    def __init__(self, start,stop,step=1):
        self.start = start
        self.stop = stop
        self.step = step
        self.current = start
    def _iter_(self):
        return self
    def _next_(self):
        if self.current >= self.stop:
            raise StopIteration
        value = self.current
        self.current += self.step
        return value
    
for n in MyRange(12,20):
    print(n)
        pass