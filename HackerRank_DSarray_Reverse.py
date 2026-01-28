""" An array is a data structure that stores elements of the same type in a contiguous block of memory. In an array, , of size , each memory location has some unique index,  (where ), that can be referenced as  or .

Your task is to reverse an array of integers.

Note: If you've already solved our C++ domain's Arrays Introduction challenge, you may want to skip this.

Example A =[1, 2, 3]

Return [3,2,1]"""

my_array = [1, 2, 3]
n = len(my_array)
for i in range(n-1):
    for j in range(n-i-1):
        (my_array[j], my_array[j+1]) = my_array[j+1], my_array[j]
print("Sorted array:", my_array)

#
# Complete the 'reverseArray' function below.
#
# The function is expected to return an INTEGER_ARRAY.
# The function accepts INTEGER_ARRAY a as parameter.
#

def reverseArray(a):
    # Write your code here
    return a[::-1]

a = [1, 2, 3]
print(reverseArray(a))
