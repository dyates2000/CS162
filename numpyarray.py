import numpy as np

# 1. Make a random 5x5 array using numbers from 0 to 9
array = np.random.randint(0, 10, size=(5, 5), dtype=int)

# 2. Print the entire array
print("Array:")
print(array)

# 3. Print the number from the 2nd row, 3rd column
print("\n2nd row, 3rd column value:")
print(array[1, 2])   # index 1 = row 2, index 2 = column 3

# 4. Print the sum of all elements
print("\nSum of all elements:")
print(array.sum())

# 5. Print the mean (average) of each row
print("\nMean of each row:")
print(np.mean(array, axis=1))

# 6. Print the maximum value in each column
print("\nMax value in each column:")
print(np.max(array, axis=0))