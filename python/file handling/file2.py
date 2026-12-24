try:
    f = open("employeedata.txt", "x")
    print("File created")
except:
    print("File already exists")

f = open("employeedata.txt", "a")

no = int(input("Enter number of employees: "))

for i in range(no):
    print("\nEnter Employee Details")

    empid = input("Enter Employee ID: ")
    name = input("Enter Employee Name: ")
    salary = input("Enter Salary: ")
    designation = input("Enter Designation: ")

    f.write(empid + "," + name + "," + salary + "," + designation + "\n")

f.close()


f = open("employeedata.txt", "r")

print("\n========== EMPLOYEE RECORDS ==========")

data = f.read()
print(data)

f.close()