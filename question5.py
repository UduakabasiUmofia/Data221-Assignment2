import pandas as pd

FILENAME = "student.csv"

# load dataset
df = pd.read_csv(FILENAME)

# create grade_band column
def get_band(grade):
    # classify based on grade value
    if grade <= 9:
        return "Low"
    elif 10 <= grade <= 14:
        return "Medium"
    else:
        return "High"

df["grade_band"] = df["grade"].apply(get_band)

# group by grade_band
grouped = df.groupby("grade_band")

# calculate number of students
num_students = grouped.size()

# calculate average absences
avg_absences = grouped["absences"].mean()

# calculate percentage with internet access
internet_percent = grouped["internet"].mean() * 100

# combine everything into one table
summary = pd.DataFrame({
    "num_students": num_students,
    "avg_absences": avg_absences,
    "percent_internet": internet_percent
})

# round numeric columns
summary["avg_absences"] = summary["avg_absences"].round(2)
summary["percent_internet"] = summary["percent_internet"].round(2)

# save to csv
summary.to_csv("student_bands.csv")

# print result
print(summary)
