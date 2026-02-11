age = 18 #Integer
temperature = 37.13 #Float
greeting = "Hey! Hey!" #String
isMarried = True #Boolean

print("I am",age,"years old")
print("The body temperature of the patient is",temperature,"degrees celcius")
print(greeting, "Sean")
print("Are you married? :", isMarried)

#Data Structures - Multiple values stored in a single variable
cars = ["Toyota", "Audi", "Volvo", "BMW"] #List - Ordered and changeable
languages = ["Python", "Java", "C++"] #Array - Similar datatypes
fruits = ("Mango", "Banana", "Apple", "Strawberry") #Tuple - Ordered and Unchangeable
countries = {"Italy", "Germany", "France", "England"} #Set - Unordered and unchangeable
student = {
    "firstname" : "Sean",
    "age" : 18,
    "course" : "FullStack",
    "gender" : "Male",
} #Dictionary

print(cars)
print(fruits)
print(countries)
print(student)
print(student["firstname"])

#Typecasting - Converting from one datatype to another
print(int(temperature))
