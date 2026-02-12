# The instructor will demonstrate the memory difference between a generator and a list comprehension for a very large sequence.
# Step 1: Create a function that returns a list of one million squares ([i*i for i in range(1_000_000)]). Measure its memory usage and execution time.
# Step 2: Create a generator function that yields squares (yield i*i). Compare its memory usage and execution time, highlighting the immediate difference.
# Step 3: Introduce the send() method with a simple example. Create a generator that can receive a new number to add to its sequence.
# Example: def adder(): total = 0; while True: x = yield; total += x; print(total)
import time
import sys
def gen_squares(n):
    for i in range(n):
        yield i*i
start_time = time.time()
squares_list = gen_squares(1000000)
# squares_list= [1*1 for i in range(1000000)]
end_time= time.time()
print("memory usage", sys.getsizeof(squares_list),"bytes")
print("execution time ", end_time- start_time,"seconds")