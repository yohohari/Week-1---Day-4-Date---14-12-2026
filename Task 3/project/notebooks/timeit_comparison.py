# Python Performance Comparison
# List Comprehension vs For Loop
# Using Jupyter %timeit

def list_comprehension():
    return [x * x for x in range(1000)]

def for_loop():
    result = []
    for x in range(1000):
        result.append(x * x)
    return result

# Benchmark cells (Jupyter/IPython magic commands):
# %timeit list_comprehension()
# %timeit for_loop()

# For running benchmarks in a normal Python script:
import timeit

print("List comprehension:")
print(timeit.timeit("list_comprehension()", globals=globals(), number=1000))

print("For loop:")
print(timeit.timeit("for_loop()", globals=globals(), number=1000))
