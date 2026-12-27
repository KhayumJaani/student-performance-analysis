import pandas as pd
import matplotlib.pyplot as plt

# 1. Load the data
df = pd.read_csv("StudentsPerformance.csv")

# 2. Check and clean
print(df.head())
print("Missing values:\n", df.isnull().sum())
df = df.drop_duplicates().dropna()

# 3. Add new columns
scores = ["math score", "reading score", "writing score"]
df["average"] = df[scores].mean(axis=1)
df["result"] = df["average"].apply(lambda x: "Pass" if x >= 40 else "Fail")

# 4. Analyse
print(df[scores].describe())
print(df["result"].value_counts())
by_prep = df.groupby("test preparation course")["average"].mean()
by_lunch = df.groupby("lunch")["average"].mean()
print(by_prep)
print(by_lunch)

# 5. Draw and save charts
def save_bar(data, title, filename):
    data.plot(kind="bar", title=title, ylabel="Average score", rot=0)
    plt.tight_layout()
    plt.savefig(filename)
    plt.close()

save_bar(by_prep, "Score by test preparation", "test_prep.png")
save_bar(by_lunch, "Score by lunch type", "lunch.png")

df["average"].plot(kind="hist", bins=20, title="Distribution of average scores")
plt.xlabel("Average score")
plt.tight_layout()
plt.savefig("distribution.png")
plt.close()
