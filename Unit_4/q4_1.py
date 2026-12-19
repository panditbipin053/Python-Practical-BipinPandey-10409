# Name: Bipin Pandey
# Roll No: 10409
# Unit / Question: Unit 4, Q4.1

from collections import Counter
from datetime import datetime, timedelta

levels = ["INFO", "WARNING", "ERROR"]
messages = ["User login successful", "Disk space low", "Database connection failed"]

with open("server.log", "w") as f:
    start = datetime(2026, 12, 1, 9, 0)
    for i in range(24):
        stamp = start + timedelta(minutes=i * 5)
        f.write(f"{stamp} {levels[i % 3]} {messages[i % 3]}\n")

with open("server.log", "r") as f:
    content = f.read()

lines = content.splitlines()
words = content.split()
level_count = {lv: sum(line.split()[2] == lv for line in lines) for lv in levels}
top5 = Counter(w.lower() for w in words if w.isalpha()).most_common(5)

with open("report.txt", "w") as f:
    f.write("SERVER LOG REPORT\n")
    f.write(f"Lines: {len(lines)}\nWords: {len(words)}\nCharacters: {len(content)}\n")
    for lv, n in level_count.items():
        f.write(f"{lv}: {n}\n")
    f.write("Top 5 words:\n")
    for word, n in top5:
        f.write(f"  {word}: {n}\n")

with open("audit.txt", "a") as f:
    f.write(f"Report generated at {datetime.now()}\n")

with open("report.txt") as f:
    print(f.read())
