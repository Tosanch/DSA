my_array = [7, 12, 9, 4, 11]
minVal = my_array[0]

for index in my_array:
    if index < minVal:
        minVal = index

print(minVal)