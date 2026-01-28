""" Fibonacci Algorithm using Loop """

prev1 = 1
prev2 = 0

print(prev2)
print(prev1)
for fib in range(18):
    fib = prev1 + prev2
    prev2 = prev1
    prev1 = fib
    print(fib)
