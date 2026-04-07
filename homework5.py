def fibonacci(n):
    """Recursive function to find the n-th Fibonacci number"""
    if n <= 1:
        return n
    else:
        return fibonacci(n-1) + fibonacci(n-2)

# Number of terms to print
n_terms = 10

if n_terms <= 0:
    print("Please enter a positive integer.")
else:
    print(f"Fibonacci sequence (first {n_terms} terms):")
    for i in range(n_terms):
        print(fibonacci(i), end=" ")
