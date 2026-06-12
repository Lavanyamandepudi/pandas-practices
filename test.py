import pandas as pd

# Make a small table
data = {
    "Name": ["Ali", "Sara", "John"],
    "Age": [25, 30, 22]
}
df = pd.DataFrame(data)

print(df)
print("Average age:", df["Age"].mean())
print("Oldest age:", df["Age"].max())