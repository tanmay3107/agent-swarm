# calculate_fibonacci(10)

"""
This function calculates the Fibonacci numbers up to a given number.
:param n: Maximum value of the Fibonacci sequence. 
:return: A list with all the calculated Fibonacci numbers.
"""

def calculate_fibonacci(n):
    if n <= 1:
        return n
    else:
        return calculate_fibonacci(n - 1) + calculate_fibonacci(n - 2)

print(calculate_fibonacci(10))
