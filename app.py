# Question 1
print("Q1: Repeat Tuple Three Times")

t = (1, 2, 3)
print(t * 3)

# ---------------------------------

# Question 2
print("\nQ2: Join Three Tuples")

t1 = (1, 2)
t2 = (3, 4)
t3 = (5, 6)

print(t1 + t2 + t3)

# ---------------------------------

# Question 3
print("\nQ3: Check Element Exists")

t = (10, 20, 30, 40)

if 30 in t:
    print("Element Found")
else:
    print("Element Not Found")

# ---------------------------------

# Question 4
print("\nQ4: Total, Highest, Lowest")

t = (10, 5, 25, 8, 15)

total = 0
highest = t[0]
lowest = t[0]

for i in t:
    total += i

    if i > highest:
        highest = i

    if i < lowest:
        lowest = i

print("Total =", total)
print("Highest =", highest)
print("Lowest =", lowest)

# ---------------------------------

# Question 5
print("\nQ5: Values Greater Than 10")

n = (3, 14, 7, 22, 9, 41, 18, 5)

result = ()

for i in n:
    if i > 10:
        result += (i,)

print(result)

# ---------------------------------

# Question 6
print("\nQ6: Count Elements Without len()")

s = {"cat", "dog", "bird", "fish"}

count = 0

for i in s:
    count += 1

print("Count =", count)

# ---------------------------------

# Question 7
print("\nQ7: Combine Two Sets")

s1 = {1, 2, 3}
s2 = {3, 4, 5}

print(s1.union(s2))

# ---------------------------------

# Question 8
print("\nQ8: Common Elements")

s1 = {1, 2, 3, 4}
s2 = {3, 4, 5, 6}

print(s1.intersection(s2))

# ---------------------------------

# Question 9
print("\nQ9: Elements In Either Set")

s1 = {1, 2, 3, 4}
s2 = {3, 4, 5, 6}

print(s1.union(s2))