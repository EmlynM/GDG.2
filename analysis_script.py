import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load datase
df = pd.read_csv("participants.csv")

# 1. Attendance patterns by Year/Department
attendance_counts = df.groupby(["Year", "Department"]).size().reset_index(name="count")
pivot_counts = attendance_counts.pivot(index="Year", columns="Department", values="count").fillna(0)

pivot_counts.plot(kind="bar", stacked=True, figsize=(10, 6))
plt.title("Participant Counts by Year and Department")
plt.ylabel("Number of Participants")
plt.savefig("participant_counts_by_year_dept.png")
plt.close()

# 2. Average Feedback Score per Department
avg_feedback = df.groupby("Department")["FeedbackScore"].mean().reset_index()

sns.barplot(x="Department", y="FeedbackScore", data=avg_feedback, palette="viridis")
plt.title("Average Feedback Score per Department")
plt.xticks(rotation=45)
plt.savefig("avg_feedback_per_department.png")
plt.close()

# 3. Sponsorship distribution by Department
sponsor_counts = df[df["Sponsored"].str.lower() == "yes"].groupby("Department").size().reset_index(name="count")

sns.barplot(x="Department", y="count", data=sponsor_counts, palette="magma")
plt.title("Sponsored Participants by Department")
plt.xticks(rotation=45)
plt.savefig("sponsored_counts_by_department.png")
plt.close()

# Print quick insights
print("Total Participants:", len(df))
print("Departments:", df["Department"].nunique())
print("Years:", df["Year"].nunique())
print("\nAverage Feedback per Department:\n", avg_feedback)
print("\nSponsorship Counts by Department:\n", sponsor_counts)
