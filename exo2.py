import numpy as np
import matplotlib.pyplot as plt


np.random.seed(101)
grades_of_students = np.random.randint(0, 21,size=(100, 5))
modules = ['THL', 'DSS', 'DB', 'SE', 'RE']


# print(grades_of_students[:5])
#
#
#
mean_student = grades_of_students.mean(axis=1)


mean_module = grades_of_students.mean(axis=0)
median_module = np.median(grades_of_students, axis=0)
var_module = grades_of_students.var(axis=0)
std_module = grades_of_students.std(axis=0)
overall_min = grades_of_students.min()
overall_max = grades_of_students.max()

thl = grades_of_students[:, 0]
p25, p50, p75 = np.percentile(thl, [25, 50, 75])


print(mean_student[:5])
print( dict(zip(modules, mean_module)))
print( dict(zip(modules, median_module)))
print( dict(zip(modules, var_module)))
print( dict(zip(modules, std_module)))
print("\nOverall min grade:", overall_min)
print("Overall max grade:", overall_max)

print("\nTHL percentiles – 25th:", p25, "50th:", p50, "75th:", p75)




mask_10_15 = (grades_of_students >= 10) & (grades_of_students <= 15)


count_10_15 = mask_10_15.sum()
print("\nNumber of grades between 10 and 15:", count_10_15)


filtered_grades = grades_of_students[mask_10_15]
print("Extracted grades between 10 and 15 (first 30 shown):")
print(filtered_grades[:30])



plt.figure()
plt.bar(modules, mean_module)
plt.title("Average grades per module")
plt.ylabel("Average grade")
plt.show()


plt.figure()
plt.boxplot(grades_of_students, labels=modules)
plt.title("Grade distribution per module")
plt.ylabel("Grades")
plt.show()




good_students = np.where((grades_of_students > 15).all(axis=1))[0]
print("\nStudents with all grades > 15:", good_students)

top5_indices = np.argsort(mean_student)[-5:][::-1]
print("\nTop 5 students (index & average):")
for idx in top5_indices:
    print(f"Student {idx} → Average: {mean_student[idx]:.2f}")


best_module_index = np.argmax(mean_module)
print("\nModule with highest average grade:", modules[best_module_index])















