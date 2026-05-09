# Q15. Write a Pandas program to read employee data from a CSV file and display department-wise average salary and highest salary employee.
import pandas as pd
# Sample employee data
data = {
    'EmployeeID': [1, 2, 3, 4, 5],
    'Name': ['Alice', 'Bob', 'Charlie', 'David', 'Eve  '],
    'Department': ['HR', 'IT', 'HR', 'IT', 'Finance'],  
    'Salary': [50000, 60000, 55000, 65000, 70000]
}
df = pd.DataFrame(data) 
# Group by department and calculate average salary and highest salary employee
department_stats = df.groupby('Department').agg(
    Average_Salary=('Salary', 'mean'),
    Highest_Salary_Employee=('Salary', lambda x: df.loc[x.idxmax(), 'Name'])
).reset_index()
print(department_stats)
#--------------------- output:---------------------
#   Department  Average_Salary Highest_Salary_Employee
# 0   Finance         70000.0                 Eve
# 1        HR         52500.0             Charlie
# 2        IT         62500.0                 David
