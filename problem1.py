class Employee:
    def __init__(self, first_name, last_name, salary):
        self.first_name = first_name
        self.last_name = last_name
        self.salary = salary

    def calculate_bonus(self, rate):
        return self.salary * rate


def main():
    employee = Employee("Alex", "Rivera", 50000)
    print(f"Employee: {employee.first_name} {employee.last_name}")
    print(f"Salary: ${employee.salary:,.2f}")
    rate = float(input("Enter the bonus rate as a decimal (0.10 for 10%): "))
    print(f"Bonus: ${employee.calculate_bonus(rate):,.2f}")


if __name__ == "__main__":
    main()
