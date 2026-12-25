import sqlite3

con=sqlite3.connect("python51.db")
print("Database created!")

cur=con.cursor()

cur.execute("""
    CREATE TABLE IF NOT EXISTS Department(
        dept_id INTEGER PRIMARY KEY AUTOINCREMENT,
        dname varchar(20) not null,
        loc varchar(20)
        )
        """)


cur.execute("""
    CREATE TABLE IF NOT EXISTS Employee(
        id INTEGER primary key AUTOINCREMENT,
        name varchar(20) not null,
        designation varchar(20),
        salary DECIMAL(10,2),
        dept_id integer,
        FOREIGN KEY (dept_id)
            REFERENCES department(dept_id)
    )
    """)


# cur.executemany("""
#     INSERT INTO Department(dname, loc)
#     VALUES (?, ?)
# """, [
#     ("Computer", "Pune"),
#     ("Mechanical", "Mumbai"),
#     ("Civil", "Nashik"),
#     ("IT", "Pune"),
#     ("ENTC", "Nagpur"),
#     ("Electrical", "Satara"),
#     ("HR", "Mumbai"),
#     ("Finance", "Delhi")
# ])

# con.commit()

# print("8 Departments inserted!")
# cur.executemany("""
#     INSERT INTO Employee(name, designation, salary, dept_id)
#     VALUES (?, ?, ?, ?)
# """, [
#     ("Atharva", "Developer", 45000, 1),
#     ("Rahul", "Manager", 60000, 2),
#     ("Om", "Engineer", 35000, 3),
#     ("Akash", "Programmer", 40000, 4),
#     ("Rohan", "Tester", 30000, 5),
#     ("Karan", "Accountant", 38000, 6),
#     ("Sahil", "HR Executive", 32000, 7),
#     ("Amit", "Analyst", 50000, 8)
# ])

# con.commit()

print("8 Employees inserted!")


cur.execute("select name,dname from Employee join Department ON Employee.dept_id=Department.dept_id")
data=cur.fetchall()
print(data)

cur.execute("""
    SELECT Employee.name, Employee.salary, Department.loc FROM Employee INNER JOIN Department ON Employee.dept_id = Department.dept_id
    where
      Department.loc = ?
""", ("Pune",))

data = cur.fetchall()

for i in data:
    print(i)

print("\nName Salary Annual Salary\n")
cur.execute("SELECT Employee.name,Employee.salary,Employee.salary*12 FROM Employee INNER JOIN Department ON Employee.dept_id = Department.dept_id ")
data =cur.fetchall()
for i in data:
    print(i)