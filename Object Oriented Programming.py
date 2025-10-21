""" OOPs Introduction : 
1. class - A logical stucture with a behaviour. 
           Every class has multiple objects that follows the blue print of a class.
           Every class has attributes and functions which are known as class members.
           Attributes gives information of a class, called as data stored in form of variables.
           Functions perform a block of code for a specific action.
2. object - Instance of a class. 
            The difference b/w a class and an object is, a class is a logical structure 
            and object is a physical entity.
3. abstraction - Hiding the implementation details, showing the essential details.
            Ex : Only user interface is visible but backend software is invisible to the user.
4. encapsulation - Binding data and function into a single entity.
            One can access this data and functions using access specifiers (public,private and protect)
            public : can be accessed by any function in any class.
            __private : can be accessed only by class.
            _protected : can be accessed by only class or a class inherited.
5. inheritance - Child class inheriting the properties of a parent class.
6. polymorphism - Implementing same method in different context.
            + : Arithmetic addition of integers
            + : Concatenation of strings
 """

print("My Ganesh") #imp basic run through

class student: #declaring class
    yno = 123 #passing attributes
    name = "abc"
    age = 25
    def read(self): #passing functions
        print("Std is reading")
    def write(self):
        print("std is writing")
std = student() #access class using creation of object
print(std.yno)
print(std.name)
print(std.age)
std.read()
std.write()

class student: #checking instance and local variables by declaring a class
    yno = 123 #instance variables or class variables - declared inside a class but outside a function
    name = "abc"
    age = 25
    def read(self): #passing functions
        yno = 345 #local variables - declared inside a function
        print(self.yno) #implicit reference - trying to call class variable.
        print("Std is reading")
    def write(self):
        print("std is writing")
std = student() #access class using creation of object
print(std.yno)
print(std.name)
print(std.age)
std.read()
std.write()

#gpt code for testing
class Student:
    def greet(self):
        print("Hello from", self)
s1 = Student()
s1.greet()  # No self passed here, but Python sends it anyway!


"""
Abstract class - A class that contains abstract methods where objects cannot be created.
Abstract method - A method that contains declaration but not definition.
Concrete class - A class that doesn't contain any abstract methods where objects can be created.
ABC - Abstract Method Class
"""
from abc import ABC, abstractmethod
class AbstractDemo(ABC):
    @abstractmethod
    def display(self):
        None #basicially nothing is declared, so this is a abstract netho, but still we must provide 
              #a decorator above it i.e, @abstractmethod to say that it is an abstract method.
    #now this on the whole is an abstract class

class Demo(AbstractDemo):
    def display(self):
        print("Abstract Method") #Method over riding has happened

obj = Demo() #creating class for concrete class only as we can't create for absract class.
obj.display()


"""
Encapsulation - Binding data and function into a single entity.
            One can access this data and functions using access specifiers (public,private and protect)
            public : can be accessed by any function in any class which is a default access specifier.
            __private : can be accessed only by class.
            _protected : can be accessed by only class or a class inherited.
"""

class Encapsulation: #usual class and object - by default public access specifier
    a = 10
    def Encap(self):
        print("Welcome to Encapsulation")
object = Encapsulation()
print(object.a)
object.Encap()

class Encapsulation: #usual class and object - but by private access specifier
    __a = 10
    def Encap(self):
        print("Welcome to Encapsulation")
        print(self.__a) #private access specifier can access attributes which are declared within the class only

object = Encapsulation()
object.Encap()



'''Inheritance - A child class(derived) acquiring the properties of a parent class(base) such as 
               attributes and functions.

> Single Inheritance - One parent and one child.'''
class parent: #creating parent class
    def display(self):
        print("Display")
class child(parent): #creating child class and saying that inherit the properties from the parent class by passing parent class name as one of it's parameter.
    def show(self):
        print("show")
child1 = child() #creating object for child class to access methods of child as well as parent(as child is getting inherited from parent)
child1.show()
child1.display()

'''
> Multi Level Inheritance : A process of acquiring properties level wise.
Grand parents - Parents - Child '''
class grandparents():
    def gdisplay(self):
        print("Grandparents")

class parents(grandparents):
    def pdisplay(self):
        print("Parents")

class children(parents):
    def cdisplay(self):
        print("Children")

c1 = children()
c1.gdisplay()
c1.pdisplay()
c1.cdisplay()

'''
> Hierarchial Inheritance - 1 or more child classes inheriting the properties from a single parent class'''
class parent():
    def pdisplay(self):
        print("Parent")

class child1(parent):
    def c1display(self):
        print("Child1")

class child2(parent): #here both child classes are acquiring it's properties from a  single parent class.
    def c2display(self):
        print("Child2")

obj_c1 = child1() #this object can access only parent and child1 clasess properties but not child2 class as it is derived from parent class and not child1 class. 
#If you want to access child2 method, then create a new object.
obj_c1.pdisplay()
obj_c1.c1display()
obj_c2 = child2()
obj_c2.pdisplay()
obj_c2.c2display()

'''
> Multiple Inheritance - A child class inheriting it's properties from multiple parent classes.'''
class parent1():
    def p1display(self):
        print("Parent1")

class parent2():
    def p2display(self):
        print("Parent2")

class child(parent1,parent2): #child class inherting it's properties from both parent clasess parent1 and parent2.
    def cdisplay(self):
        print("Child")

object1 = child()
object1.cdisplay()
object1.p1display()
object1.p2display()


"""
Polymorphism - Implementing same method in different context.
            + : Arithmetic addition of integers
            + : Concatenation of strings
"""
#Method Over Loading - when you create multiple methods with the same name in the same class, 
# but each has different parameters (different number of parameters or different types). 
# The program decides which method to call based on the arguments you pass.
class MOverload():
    def display(self,a=None,b=None):
        print(a,b)

obj = MOverload()
obj.display()
obj.display(10) #if nothing is given, be default it takes None as given in above args, else it takes value 10 as mentioned here.
obj.display(10,20) #Only one method is given and loading and calling it with 3 diff names based on diff parameters.

#Method Over Riding - happens when a child class has a method with the same name as a method in its parent class. 
# When you call that method on an object of the child class, the child's version of the method is used, 
# overriding the parent’s version.
# Method name should be same and number of args should be same.
class Father:
    def Transportation(self):
        print("Cycle")

class Son(Father):
    def Transportation(self):
        print("Bike") #Method Over Riding has happened here.

object = Son()
object.Transportation()
