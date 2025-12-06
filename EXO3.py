
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


data = {
    "City": ["Alger", "Annaba", "Oran", "Alger", "Oran", "Annaba", "Alger", "Oran"],
    "Department": ["Cardiology", "Neurology", "Orthopedics", "Cardiology",
                   "Neurology", "Orthopedics", "Cardiology", "Neurology"],
    "Age": [45, 60, 50, 40, 70, 35, 30, 55],
    "DaysAdmitted": [200, 150, 220, 160, 280, 210, 290, 90],
    "DailyCost": [4.5, 3.8, 4.2, 3.9, 3.5, 4.7, 4.0, 3.5],
    "Satisfaction": [200, 300, 150, 220, 280, 160, 210, 290],
    "Readmitted": [0, 1, 0, 1, 0, 0, 1, 0]
}

df = pd.DataFrame(data)


df["TotalCost"] = df["DaysAdmitted"] * df["DailyCost"]

def age_group(age):
    if age < 30:
        return "Young"
    elif age < 50:
        return "Middle"
    return "Senior"

df["AgeGroup"] = df["Age"].apply(age_group)


df["Bonus"] = df["DailyCost"] * 0.10      # Add 10% Bonus
df.rename(columns={"DailyCost": "DailyFee"}, inplace=True)  # Rename
df.drop(columns=["Bonus"], inplace=True)   # Delete Bonus

df["HighCost"] = df["TotalCost"].apply(lambda x: "Yes" if x > 60000 else "No")

def satisfaction_level(s):
    if s > 8:
        return "Excellent"
    elif s > 5:
        return "Average"
    return "Poor"

df["SatisfactionLevel"] = df["Satisfaction"].apply(satisfaction_level)


df["Rank"] = df["TotalCost"].rank(ascending=False, method="dense")

city_summary = df.groupby("City").agg({
    "TotalCost": "mean",
    "Satisfaction": "mean",
    "Readmitted": lambda x: (x.mean() * 100)  # percentage
}).rename(columns={"Readmitted": "ReadmissionRate"})


df["RiskScore"] = (
    df["DaysAdmitted"] * 0.4 +
    df["Age"] * 0.3 +
    (100 - df["Satisfaction"] * 10) * 0.2
)

def risk_category(score):
    if score > 60:
        return "High"
    elif score > 40:
        return "Medium"
    return "Low"

df["RiskCategory"] = df["RiskScore"].apply(risk_category)


highest_risk_city = df.groupby("City")["RiskScore"].mean().idxmax()




# df["Satisfaction"].replace(0, np.nan, inplace=True)
# df["Satisfaction"].fillna(df["Satisfaction"].mean(), inplace=True)


df["Satisfaction"] = (
    df["Satisfaction"]
    .replace(0, np.nan)
    .fillna(df["Satisfaction"].mean())
)


city_codes = {"Alger": "DZ-16", "Annaba": "DZ-23", "Oran": "DZ-31"}
df["CityCode"] = df["City"].map(city_codes)

df["Readmitted"] = df["Readmitted"].map({0: "No", 1: "Yes"})




pivot_table = pd.pivot_table(
    df,
    values=["TotalCost", "Satisfaction"],
    index="City",
    columns="Department",
    aggfunc="mean"
)

grouped = df.groupby(["City", "Department"])[["TotalCost", "Satisfaction"]].mean()


df.to_csv("hospital_risk.csv", index=False)
city_summary.to_csv("city_summary.csv")



df, city_summary, pivot_table, grouped, highest_risk_city





#
# plt.style.use("ggplot")
#
#
# city_cost = df.groupby("City")["TotalCost"].sum()
#
# fig, ax = plt.subplots(figsize=(7, 5))
# bars = ax.bar(city_cost.index, city_cost.values, color="orange")
#
# ax.set_title("Total Cost per City")
# ax.set_xlabel("City")
# ax.set_ylabel("Total Cost")
#
# # Numerical labels
# for bar in bars:
#     h = bar.get_height()
#     ax.annotate(f"{h:.0f}",
#                 xy=(bar.get_x() + bar.get_width()/2, h),
#                 xytext=(0, 5),
#                 textcoords="offset points",
#                 ha="center")
#
# plt.show()
#
#
#
# fig, ax = plt.subplots(figsize=(7, 5))
#
# ax.hist(df["Satisfaction"], bins=10, edgecolor="black", color="skyblue")
# ax.set_title("Satisfaction Distribution")
# ax.set_xlabel("Satisfaction")
# ax.set_ylabel("Frequency")
#
# mean_s = df["Satisfaction"].mean()
# median_s = df["Satisfaction"].median()
#
# ax.axvline(mean_s, color="red", linestyle="--", label=f"Mean: {mean_s:.1f}")
# ax.axvline(median_s, color="green", linestyle="-.", label=f"Median: {median_s:.1f}")
# ax.legend()
#
# plt.show()
#
#
#
# fig, ax = plt.subplots(figsize=(7, 5))
#
# normal = df[df["HighCost"] == "No"]
# high = df[df["HighCost"] == "Yes"]
#
# ax.scatter(normal["TotalCost"], normal["Satisfaction"],
#            color="blue", label="Normal Cost", marker="o")
#
# ax.scatter(high["TotalCost"], high["Satisfaction"],
#            color="red", label="High Cost", marker="^")
#
# ax.set_title("Total Cost vs Satisfaction")
# ax.set_xlabel("Total Cost")
# ax.set_ylabel("Satisfaction")
# ax.legend()
#
# plt.show()
#
#
#
# cities = ["Alger", "Annaba", "Oran"]
# fig, axes = plt.subplots(1, 3, figsize=(15, 5), sharey=True)
#
# for i, city in enumerate(cities):
#     city_data = df[df["City"] == city].groupby("Department")["Satisfaction"].mean()
#
#     axes[i].bar(city_data.index, city_data.values, color="steelblue")
#     axes[i].set_title(f"{city} — Avg Satisfaction")
#     axes[i].tick_params(axis="x", rotation=45)
#
# fig.suptitle("Average Satisfaction per Department by City", fontsize=15)
# plt.show()



plt.figure(figsize=(8, 5))
sns.barplot(data=df, x="City", y="TotalCost", hue="Department")
plt.title("Average TotalCost per City (by Department)")
plt.show()

plt.figure(figsize=(8, 5))
sns.barplot(data=df, x="City", y="Satisfaction", hue="Department")
plt.title("Average Satisfaction per City (by Department)")
plt.show()



plt.figure(figsize=(7, 5))
sns.boxplot(data=df, x="City", y="RiskScore",hue="City")
plt.title("RiskScore Distribution (Boxplot)")
plt.show()

plt.figure(figsize=(7, 5))
sns.violinplot(data=df, x="City", y="RiskScore" ,hue="City")
plt.title("RiskScore Distribution (Violinplot)")
plt.show()


num_cols = ["Age", "DaysAdmitted", "DailyFee", "TotalCost",
            "Satisfaction", "RiskScore"]

plt.figure(figsize=(8, 6))
sns.heatmap(df[num_cols].corr(), annot=True, cmap="coolwarm")
plt.title("Correlation Heatmap")
plt.show()


sns.pairplot(df[["Age", "DaysAdmitted", "TotalCost",
                 "RiskScore", "City"]],
             hue="City",
             diag_kind="kde")
plt.show()


fig, axes = plt.subplots(2, 2, figsize=(14, 10))
fig.suptitle("Hospital Risk and Satisfaction Overview", fontsize=16)


sns.barplot(data=df, x="City", y="Satisfaction", ax=axes[0, 0])
axes[0, 0].set_title("Average Satisfaction per City")


sns.boxplot(data=df, x="RiskCategory", y="RiskScore", ax=axes[0, 1])
axes[0, 1].set_title("RiskScore by RiskCategory")


sns.heatmap(df[num_cols].corr(), annot=True,
            cmap="coolwarm", ax=axes[1, 0])
axes[1, 0].set_title("Correlation Heatmap")


sns.countplot(data=df, x="City", hue="Readmitted", ax=axes[1, 1])
axes[1, 1].set_title("Readmissions per City")

plt.tight_layout(rect=[0, 0, 1, 0.97])
plt.show()
