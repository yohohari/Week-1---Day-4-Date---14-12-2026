# List Comprehension vs For Loop
# Performance Comparison using %timeit

# 1. Create a List
numbers = list(range(10000))

print("List created successfully")
print("Total elements:", len(numbers))

# 2. List Comprehension
# Run this cell in Jupyter to use %timeit:
# %timeit [x * 2 for x in numbers]

# 3. For Loop
def using_for_loop(numbers):
    result = []

    for x in numbers:
        result.append(x * 2)

    return result

# Run this cell in Jupyter to use %timeit:
# %timeit using_for_loop(numbers)

# 4. Conclusion
# List comprehension is concise and easy to read.
# For loop is useful for complex operations.
# %timeit measures execution time.
# List comprehension is generally faster for simple operations.
# Performance may vary depending on the system.
