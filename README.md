# Python List Operations Exercise

This project demonstrates basic list operations in Python, including creating, appending, inserting, extending, removing, sorting, and finding elements in a list.

## What You Will Learn

- How to create an empty list
- How to add elements to a list using `append()`
- How to insert an element at a specific position using `insert()`
- How to extend a list with another list using `extend()`
- How to remove the last element using `pop()`
- How to sort a list in ascending order using `sort()`
- How to find the index of a specific value using `index()`

## Code Overview

```python
# 1. Create an empty list
my_list = []

# 2. Append elements one by one
my_list.append(10)
my_list.append(20)
my_list.append(30)
my_list.append(40)

# 3. Insert 15 at second position (index 1)
my_list.insert(1, 15)

# 4. Extend the list with [50, 60, 70]
my_list.extend([50, 60, 70])

# 5. Remove the last element
my_list.pop()

# 6. Sort the list in ascending order
my_list.sort()

# 7. Find and print the index of value 30
index_30 = my_list.index(30)
print("Index of 30 is:", index_30)
