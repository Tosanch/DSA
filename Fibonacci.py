def fib(n):
    if n <= 1:
        return n
    a, b = 0, 1
    for n in range(2, n+1):
        a, b = b, a + b
    return b

# Example
print(fib(10))  # Output: 55
