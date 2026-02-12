import pandas as pd

FILENAME = "student.csv"

# load the dataset
df = pd.read_csv(FILENAME)

# filter based on the conditions
filtered_df = df[
    (df["studytime"] >= 3) &
    (df["internet"] == 1) &
    (df["absences"] <= 5)
]

# save the filtered data to a new file
filtered_df.to_csv("high_engagement.csv", index=False)

# print number of students saved
print("Number of students saved:", len(filtered_df))

# print average grade
print("Average grade:", round(filtered_df["grade"].mean(), 2))

