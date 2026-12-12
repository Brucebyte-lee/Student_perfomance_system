import numpy as np
marks=np.array([85,67,92,45,76,88,90,55,])
print(marks)
print("mean: ",np.mean(marks))
print("Average: ",np.average(marks))
print("Max: ",np.max(marks))
print("Min: ",np.min(marks))
result=marks[marks>50]
print("Marks greater than 50: ",result)
result=marks[marks<50]
print("Marks less than 50: ",result)    
passed=marks[marks>=50]
failed=marks[marks<50]
print("Passed students: ",passed)
print("Failed students: ",failed)
names=np.array(["stacy","Bruce","Bob","Eve","Charlie","David","Frank","Grace"])
passed_names=names[marks>=50]
failed_names=names[marks<50]
print("Passed students names: ",passed_names)
print("Failed students names: ",failed_names)
sorted_indices=np.argsort(marks)
sorted_marks=marks[sorted_indices]
sorted_names=names[sorted_indices]
print("Sorted marks: ",sorted_marks)
print("Sorted names: ",sorted_names)

passed=np.size(passed)
failed=np.size(failed)
print("Number of passed students: ",passed)
print("Number of failed students: ",failed)
pass_percentage=(passed/len(marks))*100
fail_percentage=(failed/len(marks))*100
print("Pass percentage: ",pass_percentage)
print("Fail percentage: ",fail_percentage)
status=np.where(marks>=50,"Pass","Fail")
sorted_status=status[sorted_indices]
print("Student perfomance report")
print("**************************")

conditions=[
        marks>=80,
        marks>=70,  
        marks>=60,
        marks>=50,
        marks<50
    ]
grades=[
        "A","B","C","D","E"]
result=np.select(conditions,grades,default="E")
sorted_grades=result[sorted_indices]
print("Grades: ",result)
print("Student perfomance report")
print("**************************")
for i in range(len(names)):
    print(
        i+1,
        sorted_names[i],
        sorted_marks[i],
        sorted_status[i],
        sorted_grades[i]
    )



