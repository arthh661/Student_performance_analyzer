import numpy as np
import os

base_path = os.path.dirname(__file__)
file_path = os.path.join(base_path, "Student.csv")
try:

    with open(file_path, "r") as file:
        content = file.read()
        print(content)
except FileNotFoundError:
    print("File not found ")
data = np.genfromtxt(file_path, delimiter=",", dtype=str,skip_header=1)#usecols(1,2)use to select specific columns
print(data)
print(type(data))
marks = data[:, :3].astype(float) 
fail_subject = np.any(marks<33,axis=1)
total_marks= np.sum(marks,axis=1)
print(total_marks)
fail_total = np.sum(marks,axis=1)<120
final_fail = fail_subject | fail_total
result= np.where(final_fail,'fail','pass')
print(result)
#total_students = len(data)
#print("Total_students: ",total_students)
print("Total_student: ", data.shape[0])
pass_students = np.sum(result == 'pass')
print("Pass_students: ", pass_students)
fail__student = np.sum(result=='fail')
print("Fail_students: ", fail__student)
pass_percentage = (pass_students/data.shape[0])*100
print("Pass_percentage: ", pass_percentage)
avg_marks = np.mean(marks,axis=0)
print("Average_Marks: ",avg_marks)
Fail_count_per_subject = np.sum(marks<33,axis=0)
print("Fail_count_per_subject: ",Fail_count_per_subject)
At_risk = np.sum(marks<35,axis = 1)
critical_students = total_marks<110

weak_students = At_risk | critical_students
print("Weak students: ",np.where(weak_students,'critical','non-critical'))
std_deviation = np.std(marks,axis=1)
print("Standard_deviation: ",std_deviation)
PERFORMANCE = np.where(std_deviation<5,'consistent','inconsistent')
print("Performance: ", PERFORMANCE)
total_consistent = np.sum(PERFORMANCE=='consistent')
print("Total_consistent_students: ", total_consistent)
total_inconsistent = np.sum(PERFORMANCE=='inconsistent')
print("Total_inconsistent_students: ", total_inconsistent)


results_summary = np.where((result=='pass') & (PERFORMANCE=='consistent'),'Excellent',np.where((result=='pass') & (PERFORMANCE=='inconsistent'),'Needs Improvement',' fail'))
print("Results_summary: ", results_summary)

print(np.sum(results_summary=='fail'))
#check =results_summary.size
#print(check)
#print(marks)
"""total = np.sum(data[:20, :3].astype(float),axis=1)
print("Total_marks:", total)
pass_fail = np.where(total>120,"pass","fail")
print("pass/fail:",pass_fail)
pass_students = total[total>120]
print("Pass_students:", pass_students)"""





#print(os.getcwd())

