import pandas as pd
import matplotlib.pyplot as plt
data={
    "Name":["A","B","C","D"],
    "Study_hours":[2,4,6,8],
    "marks":[45,60,75,90]
    }
df=pd.DataFrame(data)
print(df)
print(df.describe())
print(df.head(2))
print(df["marks"].mean())
print(df.isnull().sum())
df.loc[1,"marks"]=None
print(df)
df["marks"]=df["marks"].fillna(df["marks"].mean())
print(df)
print(df.corr(numeric_only=True))
if __name__ == "__main__":
    plt.scatter(df["Study_hours"], df["marks"])

    plt.xlabel("Study hours")
    plt.ylabel("marks")
    plt.title("Study Hours vs Marks")

    plt.show()
import pandas as pd

data = pd.read_csv("student-mat.csv", sep=";")

print(data.head())
print(data.shape)
print(data.columns)
print(data.info())
print(data.isnull().sum())
print(data.describe())
print(data[["studytime", "G1", "G2", "G3"]].head())
X = data[["studytime", "G1", "G2"]]
y = data["G3"]

print("Input Features:")
print(X.head())

print("Target:")
print(y.head())


