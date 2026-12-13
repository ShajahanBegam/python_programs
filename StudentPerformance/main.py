import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


df = pd.read_csv("student_performance.csv")


df["Total"] = df[["Maths", "Science", "English"]].sum(axis=1)
df["Average"] = df["Total"] / 3


df["Result"] = df["Average"].apply(
    lambda x: "Pass" if x >= 40 else "Fail"

)


print("\nSTUDENT PERFORMANCE ANALYSIS")
print(df)


print("\nClass Average:")
print(df[["Maths", "Science", "English"]].mean())


topper = df.loc[df["Total"].idxmax()]
print("\nTopper:")
print(topper["Name"])
print("Total Marks:", topper["Total"])


print("\nPass and Fail Count:")
print(df["Result"].value_counts())


print("\nHighest Marks:")
print(df[["Maths", "Science", "English"]].max())


df.to_csv("student_analysis_result.csv", index=False)


plt.figure(figsize=(6, 4))
sns.barplot(data=df, x="Name", y="Average",width=0.5)
plt.title("Student Average Marks")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("student_average_marks.png")
plt.show()


df[["Maths", "Science", "English"]].mean().plot(
    kind="bar",
    title="Subject-wise Average Marks"
)
plt.ylabel("Average Marks")
plt.tight_layout()
plt.savefig("subject_wise_average_marks.png")
plt.show()


sns.countplot(data=df, x="Result")
plt.title("Pass and Fail Analysis")
plt.savefig("pass_fail_analysis.png")
plt.show()

print("\nAnalysis Completed!")