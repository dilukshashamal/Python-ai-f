# class -> Blueprint/template
# object -> Instance of a class

# Define a class
# class Car:
#     def __init__(self, brand, model):
#         self.brand = brand
#         self.model = model
    
#     def drive(self):
#         print(f"{self.brand} {self.model} is driving!")


# car1 = Car("Tesla","Model S")
# car2 = Car("BMW","X5")

# car1.drive()
# car2.drive()

class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def show_info(self):
        print(f"Name: {self.name}, salary: {self.salary}")

class Manager(Employee):
    def __init__(self, name, salary, team_size):
        super().__init__(name, salary)   # call parent constructor
        self.team_size = team_size

    def show_info(self):
        super().show_info()              # call parent method
        print(f"Team Size: {self.team_size}")

m = Manager("John",80000, 6)
m.show_info()   

        

