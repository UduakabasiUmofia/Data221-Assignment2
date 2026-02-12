import pandas as pd

FILENAME = "crime.csv"

# load dataset
df = pd.read_csv(FILENAME)

# create risk column based on ViolentCrimesPerPop
df["risk"] = df["ViolentCrimesPerPop"].apply(
    lambda x: "HighCrime" if x >= 0.50 else "LowCrime"
)

# group by risk and calculate average unemployment
avg_unemployment = df.groupby("risk")["PctUnemployed"].mean()

# round results
avg_unemployment = avg_unemployment.round(2)

# print results clearly
for group, value in avg_unemployment.items():
    print(f"{group} average unemployment rate: {value}")
