# Name: Bipin Pandey
# Roll No: 10409
# Unit / Question: Unit 1, Q1.1

def read_int(msg):
    while True:
        try:
            n = int(input(msg))
            if n > 0:
                return n
        except ValueError:
            pass
        print("Enter a positive whole number.")

while True:
    print("\n1.Prime 2.Armstrong/Palindrome 3.GCD/LCM 4.Pyramid 5.Future 6.Exit")
    ch = input("Choice: ")
    if ch == "6":
        break
    elif ch == "5":
        pass  # placeholder for a future option
    elif ch == "1":
        n = read_int("Number: ")
        factors, d, t = [], 2, n
        while t > 1:
            if t % d == 0:
                factors.append(d)
                t //= d
            else:
                d += 1
        print("Prime factors:", factors)
        print("Prime" if len(factors) == 1 else "Not prime")
    elif ch == "2":
        n = read_int("Number: ")
        s = str(n)
        total = 0
        for digit in s:
            total += int(digit) ** len(s)
        print("Armstrong:", total == n)
        print("Palindrome:", s == s[::-1])
    elif ch == "3":
        a, b = read_int("A: "), read_int("B: ")
        x, y = a, b
        while y:
            x, y = y, x % y
        print("GCD:", x, "LCM:", a * b // x)
    elif ch == "4":
        rows = read_int("Rows: ")
        for i in range(1, rows + 1):
            print(" " * (rows - i), end="")
            for j in range(1, i + 1):
                print(j, end=" ")
            print()
    else:
        print("Invalid choice.")
        continue
