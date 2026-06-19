output = ""

output += "Q1: Repeat Tuple Three Times\n"
t = (1, 2, 3)
output += str(t * 3) + "\n\n"

output += "Q2: Join Three Tuples\n"
t1 = (1, 2)
t2 = (3, 4)
t3 = (5, 6)
output += str(t1 + t2 + t3) + "\n\n"

output += "Q3: Check Element Exists\n"
t = (10, 20, 30, 40)
if 30 in t:
    output += "Element Found\n\n"
else:
    output += "Element Not Found\n\n"

output += "Q4: Total, Highest, Lowest\n"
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

output += f"Total = {total}\n"
output += f"Highest = {highest}\n"
output += f"Lowest = {lowest}\n\n"

output += "Q5: Values Greater Than 10\n"
n = (3, 14, 7, 22, 9, 41, 18, 5)

result = ()

for i in n:
    if i > 10:
        result += (i,)

output += str(result) + "\n\n"

output += "Q6: Count Elements Without len()\n"
s = {"cat", "dog", "bird", "fish"}

count = 0
for i in s:
    count += 1

output += f"Count = {count}\n\n"

output += "Q7: Combine Two Sets\n"
s1 = {1, 2, 3}
s2 = {3, 4, 5}

output += str(s1.union(s2)) + "\n\n"

output += "Q8: Common Elements\n"
s1 = {1, 2, 3, 4}
s2 = {3, 4, 5, 6}

output += str(s1.intersection(s2)) + "\n\n"

output += "Q9: Elements In Either Set\n"
output += str(s1.union(s2)) + "\n"

with open("output.txt", "w") as f:
    f.write(output)

print("Output saved to output.txt")