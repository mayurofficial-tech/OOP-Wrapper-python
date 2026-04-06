class employee:
    def __init__(self, name,age,Emp_id,salary):
        self.name = name
        self.age = age
        self.__Emp_id = Emp_id
        self.__salary = salary

    def get_id(self):
        return self.__Emp_id
    def get_salary(self):
        return self.__salary

    def set_salary(self,salary):
        self.__salary = salary

    def set_emp_id(self,emp_id):
        self.__Emp_id = emp_id

    def display(self):
        print(f"id:{self.__Emp_id}\nName: {self.name}\nAge: {self.age}\nSalary: {self.__salary}")

    def __str__(self):
        return f"{self.name},{self.__Emp_id}"

    def __eq__(self, other):
        return self.__salary == other.__salary

    def __lt__(self, other):
        return self.__salary < other.__salary

    def __gt__(self, other):
        return self.__salary > other.__salary

class manager(employee):
    def __init__(self,Emp_id,name,age,salary,department):
        super().__init__(name,age,Emp_id,salary)
        self.department = department

    def display(self):
        super().display()
        print("Department:",self.department)

class developer(employee):
    def __init__(self,Emp_id,name,age,salary,p_l):
        super().__init__(name,age,Emp_id,salary)
        self.p_l = p_l

    def display(self):
        super().display()
        print("Employee programming language:",self.p_l)

employees={}
e={}
def c_employee():
    id=input("Enter Employee ID: ")
    name = input("Enter your name: ")
    age = input("Enter your age: ")
    salary = input("Enter your salary: ")
    emp=employee(name,age,id,salary)
    employees[id] = emp
    print(f"Employee created!:id={id},name={name},age={age},salary={salary}")

def c_manager():
    id=input("Enter Employee ID: ")
    name = input("Enter your name: ")
    age = input("Enter your age: ")
    salary = input("Enter your salary: ")
    department = input("Enter your department: ")
    man=manager(id,name,age,salary,department)
    employees[id] = man
    print(f"Manager created!:id:{id},name={name},age={age},salary={salary},department={department}")

def c_developer():
    id=input("Enter Employee ID: ")
    name = input("Enter your name: ")
    age = input("Enter your age: ")
    salary = input("Enter your salary: ")
    pr_l = input("Enter your programming language: ")
    dev=developer(id,name,age,salary,pr_l)
    employees[id] = dev
    print(f"Developer created!:id:{id},name={name},age={age},salary={salary},programming_language={pr_l}")

def s_details():
    print("\n1. Show all Employees")
    print("2. Show all Managers")
    print("3. Show all Developers")
    choice = input("Enter your choice: ")

    if choice == '1':
        print("\n--- Employee Details ---")
        for emp in employees.values():
            if isinstance(emp,employee):
                emp.display()
                print("-------------------------")
    elif choice == '2':
        print("\n--- Manager Details ---")
        for emp in employees.values():
            if isinstance(emp, manager):
                emp.display()
                print("-------------------------")
    elif choice == '3':
        print("\n--- Developer Details ---")
        for emp in employees.values():
            if isinstance(emp, developer):
                emp.display()
                print("-------------------------")
    else:
        print("Invalid choice.")


def com_salary():
    id1=input("Enter 1 Employee ID: ")
    id2=input("Enter 2 Employee ID: ")
    if id1 in employees and id2 in employees:
        if employees[id1] > employees[id2]:
            print(f"{employees[id1]} salary higher than {employees[id2]}")
        elif employees[id1] < employees[id2]:
            print(f"{employees[id1]} salary lessthen than {employees[id2]}")
        else:
            print(f"{employees[id1]} salary equal to {employees[id2]}")
    else:
        print("Employee not found")

while True:
    print("\n--- Python OOP Project: Employee Management System ---")
    print("1. Create an Employee")
    print("2. Create a Manager")
    print("3. Create a Developer")
    print("4. Show Details")
    print("5. Compare Salaries")
    print("6. Exit")
    choice = int(input("Enter your choice: "))
    if choice == 1:
        c_employee()
    elif choice == 2:
        c_manager()
    elif choice == 3:
        c_developer()
    elif choice == 4:
        s_details()
    elif choice == 5:
        com_salary()
    elif choice == 6:
        break



