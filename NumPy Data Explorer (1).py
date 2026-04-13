import numpy as np
import time

print("\n--- ARRAY CREATION ---")
arr = np.array([[1, 2, 3], [4, 5, 6]])
print(arr)

zeros = np.zeros((2, 3))
ones = np.ones((2, 3))
rand = np.random.rand(2, 3)

print("\nZeros:\n", zeros)
print("\nOnes:\n", ones)
print("\nRandom:\n", rand)

print("\n--- INDEXING & SLICING ---")
print("Element [0,1]:", arr[0, 1])
print("First row:", arr[0])
print("Second column:", arr[:, 1])

print("\n--- MATHEMATICAL OPERATIONS ---")
print("Addition:\n", arr + 2)
print("Multiplication:\n", arr * 2)
print("Square:\n", arr ** 2)

print("\n--- AXIS OPERATIONS ---")
print("Sum (all):", np.sum(arr))
print("Sum (axis=0):", np.sum(arr, axis=0))
print("Sum (axis=1):", np.sum(arr, axis=1))

print("\n--- STATISTICAL OPERATIONS ---")
print("Mean:", np.mean(arr))
print("Median:", np.median(arr))
print("Standard Deviation:", np.std(arr))

print("\n--- RESHAPING ---")
reshaped = arr.reshape(3, 2)
print(reshaped)

print("\n--- BROADCASTING ---")
b = np.array([10, 20, 30])
print(arr + b)

print("\n--- SAVE & LOAD ---")
np.save("data.npy", arr)
loaded = np.load("data.npy")
print("Loaded Array:\n", loaded)

print("\n--- PERFORMANCE COMPARISON ---")
size = 1000000

list1 = list(range(size))
list2 = list(range(size))

start = time.time()
result_list = [list1[i] + list2[i] for i in range(size)]
end = time.time()
print("Python list time:", end - start)

np1 = np.arange(size)
np2 = np.arange(size)

start = time.time()
result_np = np1 + np2
end = time.time()
print("NumPy time:", end - start)
