class employee:
    def __init__(self):
        self.__salary = 50000

    def increment (self):
        self.__salary += 10000

    def deduct(self):
        self.__salary -= 5000

    def get_salary(self):
        print("salary =", self.__salary)

emp1 = employee()
print("employee 1:")
emp1.get_salary()
emp1.increment()
emp1.get_salary()
emp1.deduct()
emp1.get_salary()

emp2 = employee() 
print("\nemployee 2:")
emp2.get_salary()
emp2.increment()
emp2.get_salary()
emp2.deduct()
emp2.get_salary()


