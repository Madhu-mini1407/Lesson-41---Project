def fibonacci_recur(n):
    if n <= 1:
        return n
    else:
        return fibonacci_recur(n - 1) + fibonacci_recur(n - 2)

for i in range(10):
    print(fibonacci_recur(i))