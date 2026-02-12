# Objective: The class should be iterable, returning one word at a time.
# Instructions:
# Create a Sentence class that takes a string in its __init__(self,s)
# create a self.words =s.split(" ")
#self.index = 0 
# Implement the __iter__ method to return an iterator.
# Implement the __next__ method to return the next word. Words are separated by spaces.
# Handle the StopIteration exception correctly.
# Example Usage: s = Sentence("This is a sample sentence"); for word in s: print(word)