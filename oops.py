'''class Person:

    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display_details(self):
        print("Name:", self.name)
        print("Age:", self.age)

person1 = Person("Ram", 25)
person2 = Person("Bobby", 30)
person3 = Person("kiran", 22)

print("Person 1 Details:")
person1.display_details()

print("\nPerson 2 Details:")
person2.display_details()

print("\nPerson 3 Details:")
person3.display_details()

#task-2
class Counter:

    def __init__(self):
        self.count = 0

    def increment(self):
        self.count += 1

    def display(self):
        print("Current Count:", self.count)

c1 = Counter()
c1.display()

c1.increment()
c1.increment()
c1.increment()

c1.display()

#task-3
#example with self
class Person:

    def display(self):
        print("Hello, Welcome!")
p1 = Person()
p1.display()

#example without self
class Person:

    def display():
        print("Hello, Welcome!")
p1 = Person()
p1.display()


#task-4
class Book:

    def __init__(self):
        self.__title = ""
        self.__author = ""

    def set_details(self, title, author):
        self.__title = title
        self.__author = author

    def get_details(self):
        print("Book Title:", self.__title)
        print("Book Author:", self.__author)

b1 = Book()

b1.set_details("Python Programming", "John Smith")

b1.get_details()'''


#task-5
class Account:

    # Constructor
    def __init__(self, balance):
        self.__balance = balance

    # Method to deposit money
    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print("Amount deposited successfully!")
        else:
            print("Invalid deposit amount!")

    # Method to withdraw money
    def withdraw(self, amount):
        if amount <= 0:
            print("Invalid withdrawal amount!")
        elif amount <= self.__balance:
            self.__balance -= amount
            print("Amount withdrawn successfully!")
        else:
            print("Insufficient balance!")

    # Method to display balance
    def display_balance(self):
        print("Current Balance:", self.__balance)


# Creating an object
acc1 = Account(5000)

# Display initial balance
acc1.display_balance()

# Deposit money
acc1.deposit(2000)

# Withdraw money
acc1.withdraw(1500)

# Display updated balance
acc1.display_balance()


#task-6
class Person:

    # Constructor
    def __init__(self, age):
        self.__age = 0
        self.set_age(age)

    # Setter method
    def set_age(self, age):
        if age > 0:
            self.__age = age
            print("Age updated successfully!")
        else:
            print("Invalid age! Age must be greater than 0.")

    # Getter method
    def get_age(self):
        return self.__age


# Creating object
p1 = Person(25)

# Getting age
print("Person Age:", p1.get_age())

# Updating age
p1.set_age(30)

# Getting updated age
print("Updated Age:", p1.get_age())

# Trying invalid age
p1.set_age(-5)

# Display final age
print("Final Age:", p1.get_age())



