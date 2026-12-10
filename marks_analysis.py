import pandas as pd
import matplotlib.pyplot as plt

data = {
    "Name": ["Arun", "Divya", "Karthik", "Meena", "Sathya"],
    "Python": [78, 85, 62, 90, 74],
    "Maths": [65, 80, 70, 88, 72],
    "AI": [82, 79, 68, 92, 80],
}

df = pd.DataFrame(data)
df["Total"] = df[["Python", "Maths", "AI"]].sum(axis=1)
df["Average"] = df["Total"] / 3

print(df)
print("Topper:", df.loc[df["Total"].idxmax(), "Name"])

df.plot(x="Name", y=["Python", "Maths", "AI"], kind="bar")
plt.title("Student Marks")
plt.ylabel("Marks")
plt.show()
