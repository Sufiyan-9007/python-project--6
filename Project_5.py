class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def get_creation_msg(self):
        return f"Person created with name: {self.name} and age: {self.age}."

    def show_details(self):
        return f"Person Details:\nName: {self.name}\nAge: {self.age}"


class Employee(Person):
    def __init__(self, name, age, emp_id, salary):
        super().__init__(name, age)
        self.emp_id = emp_id
        self.salary = float(salary)

    def get_creation_msg(self):
        return f"Employee created with name: {self.name}, age: {self.age}, ID: {self.emp_id}, and salary: ${self.salary:.1f}."

    def show_details(self):
        return f"Employee Details:\nName: {self.name}\nAge: {self.age}\nEmployee ID: {self.emp_id}\nSalary: ${self.salary:.1f}"


class Manager(Employee):
    def __init__(self, name, age, emp_id, salary, department):
        super().__init__(name, age, emp_id, salary)
        self.department = department

    def get_creation_msg(self):
        return f"Manager created with name: {self.name}, age: {self.age}, ID: {self.emp_id}, salary: ${self.salary:.1f}, and department: {self.department}."

    def show_details(self):
        return f"Manager Details:\nName: {self.name}\nAge: {self.age}\nEmployee ID: {self.emp_id}\nSalary: ${self.salary:.1f}\nDepartment: {self.department}"


def main():
    records = []

    print("--- Python OOP Project: Employee Management System ---")

    while True:
        print("\nChoose an operation:")
        print("1. Create a Person")
        print("2. Create an Employee")
        print("3. Create a Manager")
        print("4. Show Details")
        print("5. Exit")

        choice = input("\nEnter your choice: ")

        if choice == '1':
            name = input("\nEnter Name: ")
            age = input("Enter Age: ")
            p = Person(name, age)
            records.append(p)
            print(f"\n{p.get_creation_msg()}")

        elif choice == '2':
            name = input("\nEnter Name: ")
            age = input("Enter Age: ")
            emp_id = input("Enter Employee ID: ")
            salary = input("Enter Salary: ")
            e = Employee(name, age, emp_id, salary)
            records.append(e)
            print(f"\n{e.get_creation_msg()}")

        elif choice == '3':
            name = input("\nEnter Name: ")
            age = input("Enter Age: ")
            emp_id = input("Enter Employee ID: ")
            salary = input("Enter Salary: ")
            dept = input("Enter Department: ")
            m = Manager(name, age, emp_id, salary, dept)
            records.append(m)
            print(f"\n{m.get_creation_msg()}")

        elif choice == '4':
            print("\nChoose details to show:")
            print("1. Person")
            print("2. Employee")
            print("3. Manager")
            
            sub_choice = input("Enter your choice: ")
            print()
            
            found = False
            if sub_choice == '1':
                for r in records:
                    if type(r) is Person:
                        print(r.show_details())
                        print()
                        found = True
            elif sub_choice == '2':
                for r in records:
                    if type(r) is Employee:
                        print(r.show_details())
                        print()
                        found = True
            elif sub_choice == '3':
                for r in records:
                    if type(r) is Manager:
                        print(r.show_details())
                        print()
                        found = True
            
            if not found and sub_choice in ['1', '2', '3']:
                print("No records found in this category.")

        elif choice == '5':
            print("\nExiting the system. All resources have been freed.")
            print("\nGoodbye!")
            break
            
        else:
            print("Invalid choice! Please select between 1 and 5.")

        print("\n--- Choose another operation ---")


if __name__ == "__main__":
    main()
