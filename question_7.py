# Q7. Create a program that stores employee records in tuples. Each tuple should contain employee ID, name, and salary. Display employees whose salary is above the average salary.
def calculate_average_salary(employees):
    total_salary = sum(employee[2] for employee in employees)
    average_salary = total_salary / len(employees) if employees else 0
    return average_salary

def display_employees_above_average(employees):
    average_salary = calculate_average_salary(employees)
    print(f"Average Salary: {average_salary}")
    print("Employees with salary above the average:")
    for employee in employees:
        if employee[2] > average_salary:
            print(f"ID: {employee[0]}, Name: {employee[1]}, Salary: {employee[2]}")
# Main program
employee_records = []       
num_employees = int(input("Enter the number of employees: "))
for _ in range(num_employees):  
    emp_id = input("Enter employee ID: ")
    name = input("Enter employee name: ")
    salary = float(input("Enter employee salary: "))
    employee_records.append((emp_id, name, salary))
display_employees_above_average(employee_records)
#--------------------- output:--------------------- 
# Enter the number of employees: 3
# Enter employee ID: E001
# Enter employee name: Alice
# Enter employee salary: 50000  
# Enter employee ID: E002
# Enter employee name: Bob
# Enter employee salary: 60000
# Enter employee ID: E003
# Enter employee name: Charlie
# Enter employee salary: 70000