# Create a generator function that reads lines from a hypothetical file 
# (simulated by a list of strings) and yields each line, 
# but only if it is not a comment line (starts with '#').
# Define a generator process_file_lines(lines).
# Loop through the lines.
# Use yield to return a line only if it doesn't start with '#'.
# Test the generator with a sample list of strings.

def process_file_lines(lines):
    """Generator that yields non-comment lines."""
    for line in lines:
        if not line.startswith('#'):
            yield line


# --- Test the generator ---
sample_lines = [
    "# This is a comment",
    "first line of data",
    "# Another comment",
    "second line of data",
    "third line of data",
    "# End comment"
]

for line in process_file_lines(sample_lines):
    print(line)
