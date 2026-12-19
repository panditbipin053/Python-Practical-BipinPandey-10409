# Name: Bipin Pandey
# Roll No: 10409
# Unit / Question: Unit 5, Q5.2

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

rng = np.random.default_rng(1)
subjects = ["Maths", "Physics", "Python", "English", "DBMS"]
marks = rng.integers(30, 100, size=(25, 5))
df = pd.DataFrame(marks, columns=subjects)
df.insert(0, "Name", [f"Student{i}" for i in range(1, 26)])

df["Total"] = df[subjects].sum(axis=1)
df["Percentage"] = df["Total"] / 5
df["Grade"] = pd.cut(df["Percentage"], bins=[0, 40, 55, 70, 85, 100],
                     labels=["F", "D", "C", "B", "A"], right=False, include_lowest=True)
averages = df[subjects].mean()
print(df)
print(averages)

colors = ["#4C72B0", "#DD8452", "#55A868", "#C44E52", "#8172B3"]
fig, ax = plt.subplots(figsize=(8, 5))
for i, s in enumerate(subjects):
    bar = ax.bar(i, averages[s], color=colors[i], label=s)
    ax.bar_label(bar, fmt="%.1f")
ax.set_xticks(range(5), subjects)
ax.set_title("Average Marks per Subject")
ax.set_ylim(0, 100)
ax.grid(axis="y", alpha=0.3)
ax.legend(ncols=5, fontsize=8)
fig.savefig("bar_chart.png", dpi=300)
plt.close(fig)

counts = df["Grade"].value_counts()
counts = counts[counts > 0]
explode = [0.1] + [0] * (len(counts) - 1)
plt.figure(figsize=(6, 6))
plt.pie(counts, labels=counts.index, autopct="%1.1f%%", explode=explode)
plt.title("Grade Distribution")
plt.legend(title="Grade", loc="lower right")
plt.savefig("pie_chart.png", dpi=300)
plt.close()

plt.figure(figsize=(8, 5))
plt.hist(df["Percentage"], bins=8, edgecolor="black", label="Students")
plt.title("Distribution of Overall Percentages")
plt.xlabel("Percentage")
plt.ylabel("Students")
plt.grid(alpha=0.3)
plt.legend()
plt.savefig("histogram.png", dpi=300)
plt.close()
