# Name: Bipin Pandey
# Roll No: 10409
# Unit / Question: Unit 2, Q2.2

operations = 0  # global counter

def count():
    global operations
    operations += 1

def fib(n):
    return n if n < 2 else fib(n - 1) + fib(n - 2)

def factorial(n):
    return 1 if n < 2 else n * factorial(n - 1)

def rsum(items):
    return 0 if not items else items[0] + rsum(items[1:])

def binary_search(items, x, low, high):
    if low > high:
        return -1
    mid = (low + high) // 2
    if items[mid] == x:
        return mid
    if items[mid] < x:
        return binary_search(items, x, mid + 1, high)
    return binary_search(items, x, low, mid - 1)

def greet(name="Student", greeting="Hello"):
    local_msg = f"{greeting}, {name}"  # local variable
    return local_msg

def pipeline(nums):
    clean = list(filter(lambda x: x >= 0, nums))
    evens = list(filter(lambda x: x % 2 == 0, clean))
    discounted = list(map(lambda x: round(x * 0.9, 2), clean))
    squared = list(map(lambda x: x ** 2, evens))
    return clean, evens, discounted, squared

while True:
    print("\n1.Fibonacci 2.Factorial 3.Sum+Search 4.Arguments 5.Pipeline 6.Exit")
    ch = input("Choice: ")
    try:
        if ch == "6":
            break
        elif ch == "1":
            n = int(input("Terms (max 25): "))
            print([fib(i) for i in range(min(n, 25))])
        elif ch == "2":
            n = int(input("n (0-500): "))
            if not 0 <= n <= 500:
                raise ValueError
            print(factorial(n))
        elif ch == "3":
            nums = sorted(map(int, input("Numbers: ").split()))
            x = int(input("Search: "))
            print("Sum:", rsum(nums))
            print("Index in sorted list:", binary_search(nums, x, 0, len(nums) - 1))
        elif ch == "4":
            print(greet())
            print(greet(greeting="Namaste", name="Ravi"))
        elif ch == "5":
            nums = list(map(int, input("Numbers: ").split()))
            for label, result in zip(("Clean", "Evens", "Discounted", "Squared"), pipeline(nums)):
                print(label, result)
        else:
            print("Invalid choice")
            continue
        count()
    except ValueError:
        print("Invalid input")

print("Total operations:", operations)
