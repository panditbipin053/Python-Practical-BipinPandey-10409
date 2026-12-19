# Python Programming Practical

**Name:** Bipin Pandey
**Roll No:** 10409

## Attempted Questions

| Unit | Topic | Questions Attempted |
|------|-------|---------------------|
| 1 | Python Fundamentals, Strings & Tuples | 1.1, 1.2 |
| 2 | Collections, Modules & Functions | 2.2, 2.3 |
| 3 | Object-Oriented Programming | 3.1, 3.2 |
| 4 | File Handling & NumPy | 4.1, 4.3 |
| 5 | Pandas & Matplotlib | 5.1, 5.2 |

## Requirements

- Python 3.9 or later
- Units 1 to 3 need nothing extra.
- Units 4 and 5 need: `pip install numpy pandas matplotlib`

## How to Run

Open a terminal inside the unit folder and run the file, for example:

```
cd Unit_1
python q1_1.py
```

## Project Structure

```
Python-Practical-<YourName>-<RollNo>/
├── README.md
├── Unit_1/  q1_1.py, q1_2.py
├── Unit_2/  q2_2.py, q2_3.py
├── Unit_3/  q3_1.py, q3_2.py
├── Unit_4/  q4_1.py, q4_3.py, server.log, report.txt, audit.txt
└── Unit_5/  q5_1.py, q5_2.py, bar_chart.png, pie_chart.png, histogram.png
```

## Program Explanations

### Unit 1: Fundamentals, Strings & Tuples

**Q1.1 Menu-Driven Number Theory & Pattern Suite (`q1_1.py`)**
A console menu inside a `while` loop with these options:
1. Prime factors and prime check
2. Armstrong and Palindrome check
3. GCD and LCM
4. Number pyramid using nested loops
5. Placeholder option for the future
6. Exit

Input is converted with `int()` and validated with `try-except`. `continue` re-prompts on an invalid choice, `pass` is the placeholder, and `break` exits.

**Q1.2 Text Forensics & Password Policy Auditor (`q1_2.py`)**
Takes a paragraph, a password, an email and a phone number. It reports word and sentence count, uppercase, lowercase, digit, space and symbol counts, palindrome words, reversed words, and masked email and phone. The password is checked against 5 rules (length of 10 or more, mixed case, digit, symbol, no spaces) and scored out of 5.

### Unit 2: Collections, Modules & Functions

**Q2.2 Functional Data Pipeline & Recursive Toolkit (`q2_2.py`)**
- Recursion: Fibonacci, factorial, recursive list sum and binary search.
- Default and keyword arguments in `greet()`.
- Local vs global scope: a global `operations` counter tracks how many menu actions ran.
- A `lambda`, `filter()` and `map()` pipeline removes negatives, extracts evens, applies a 10% discount and squares the evens.

**Q2.3 Fault-Tolerant Scientific Calculator & Logger (`q2_3.py`)**
Supports `+ - * /`, power, square root, log, sin, cos and tan using the `math` module. Uses `try-except-else-finally` to handle `ValueError`, `ZeroDivisionError`, `OverflowError` and a custom `NegativeSqrtError`. Valid calculations are saved in a history list, and `finally` prints an audit status every time.

### Unit 3: Object-Oriented Programming

**Q3.1 Multi-Account Banking Application (`q3_1.py`)**
A `BankAccount` class with a private `__balance`, a protected `_number`, a transaction history, and class variables for total accounts and interest rate. Methods: `deposit`, `withdraw` (blocks overdraft), `transfer`, `@classmethod set_rate` and `@staticmethod valid_number`. An interactive menu manages many accounts.

**Q3.2 University Employee & Payroll System (`q3_2.py`)**
Base class `Employee` with subclasses `FullTimeEmployee` (HRA, DA, bonus), `PartTimeEmployee` (rate x hours) and `Intern` (stipend x attendance). `calculate_salary()` is overridden in each. Mixed objects sit in one list, which shows polymorphism, and a payroll report prints the total expenditure.

### Unit 4: File Handling & NumPy

**Q4.1 Multi-File Log Analyzer & Report Generator (`q4_1.py`)**
Writes `server.log` (24 lines with timestamp, INFO/WARNING/ERROR and message), reads it back, counts lines, words, characters and each severity level, and finds the top 5 words. The report goes to `report.txt` (write mode), and an execution timestamp is appended to `audit.txt` (append mode). All files use `with` statements.

**Q4.3 NumPy Numerical Sales Matrix Analyzer (`q4_3.py`)**
Creates 120 random values, reshapes them to a (30, 4) matrix and a (3, 10, 4) weekly view. It calculates sum, mean, std and argmax along both axes, slices weeks and stores, uses boolean indexing for values above the 90th percentile, uses broadcasting for percentage share and tax, and replaces invalid values with the median using a masked array.

### Unit 5: Pandas & Matplotlib

**Q5.1 End-to-End Sales Data Cleaning & Aggregation (`q5_1.py`)**
Builds a DataFrame of 15 sales records with missing values and 2 duplicate rows. Removes duplicates, fills missing values with the median, computes `Total_Sales` as `Units_Sold * Unit_Price`, filters with `loc` and `iloc`, groups by Region and Category with `groupby().agg()`, and prints `describe()`.

**Q5.2 Multi-Chart Student Performance Report (`q5_2.py`)**
Creates marks for 25 students in 5 subjects, then computes totals, percentages and grades (A to F). It saves three charts as high-DPI PNG files:
- `bar_chart.png`: average marks per subject with value labels
- `pie_chart.png`: grade distribution with the top slice exploded
- `histogram.png`: distribution of overall percentages

## Notes

- Data in Units 4 and 5 is generated in code, so no input file is needed.
- Output files are saved in the same folder as the program.
