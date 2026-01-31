
'''
Question 4: Sorted Search with Conditions
Generate random list, sort it, find indices where value >= x, and print first match
'''
from random import random
values = [random() for i in range(20)]
x= random()

# Sort the list
values.sort()

# Find all indices where values [index] >= ×
matchingIndices = []
for index in range( len(values)):
    if values [index] >= x:
        matchingIndices. append(index)

print("Sorted values:", values)
print("x:", x)

if len(matchingIndices)>0:
    print("First index vhere value >= x:", matchingIndices[0])
else:
    print("No values were greater than or equal to x.")