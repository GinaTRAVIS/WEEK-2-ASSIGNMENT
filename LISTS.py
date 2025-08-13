# 1. Create an empty list
my_list = []

# 2. Append elements one by one
my_list.append(10)  # my_list = [10]
my_list.append(20)  # my_list = [10, 20]
my_list.append(30)  # my_list = [10, 20, 30]
my_list.append(40)  # my_list = [10, 20, 30, 40]

# 3. Insert 15 at second position (index 1, since indexing starts at 0)
my_list.insert(1, 15)  # my_list = [10, 15, 20, 30, 40]

# 4. Extend my_list with another list
my_list.extend([50, 60, 70])  # my_list = [10, 15, 20, 30, 40, 50, 60, 70]

# 5. Remove the last element
my_list.pop()  # removes 70, my_list = [10, 15, 20, 30, 40, 50, 60]

# 6. Sort the list in ascending order
my_list.sort()  # my_list = [10, 15, 20, 30, 40, 50, 60]

# 7. Find and print the index of value 30
index_30 = my_list.index(30)  # index_30 = 3
print("Index of 30 is:", index_30)
