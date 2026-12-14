class Person:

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

b1.get_details()



