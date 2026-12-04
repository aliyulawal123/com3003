
# print("hello world")

# x = 32
# y = -3.142
# print(x, "is an integer and the data type is: ", type(x))
# print(y, "is a float and the data type is: ", type(y))

# print("Testing for True in Boolean",10 > 9)
# print("Testing for False in Boolean",3 < 1)
# c = True
# d = False
# print("Start Engine ", d)

# print("The memory location of x in my processor is: ", id(x))
# print("The memory location of d in my processor is: ", id(d))

# e = "a"
# vowels = ("a", "e", "o", "u", "i", "x")
# print(vowels[-1])
# print(vowels, "what is the data type", type(vowels))

# mylist = ["book", "pen", True, False, 28, -34.56]
# print("This is my list", mylist, type(mylist))

# myset = {1,1,2,2,3,3,5}
# print(myset, "the data type is ", type(myset))

# car = {
#     "make" : "BMW",
#     "model": 320,
#     "year": 2026,
#     "Trans": "Auto",
#     "4wd": True
# }

# print("my dictionary is", car, type(car))
# print(car.keys())
# print(car.values())

# a = 1; b=2; c=3
# print("hello python")
# print(b)

# #literal method
# a_list =[2, 3 ,7, None]
# print("first item at index 0 is: ", a_list[0])

# co_list = list(vowels)
# print("The constructor list", co_list)

# legends = ["Groucho", "Chico", "Harpo", "Carlin", "Pryo"] 
# print(legends[2:3])

# legends.append("Mr Ben")
# print("Our new refreshed list", legends)

# legends.remove("Chico")
# print("Our list after deletion:", legends)
# #carl, harp, chic

# games = ["Atari", "Nintendo", "Gameboy","Sega"]
# print("The created gams list: ",games)
# games.insert(1, "Playstation")
# print("The new game list ", games)

# eng2esp = {"one": "uno", "two" :"duo", "three": "tres"}
# countries = {}
# countries["UK"] = "Europe"
# countries["China"] = "Asia"
# countries["Namibia"] = "Africa"
# print(eng2esp.keys(),eng2esp.values(),"\n", countries)

# apps = dict(twitter="USA", tiktok="China", faceapp= "Russia")
# print(apps)

# list_items =[ ["sky", "blue"], ["cloud", "rain"], ["sun","hot"]]
# print("Dictionary created from list", dict(list_items))

# avengers = {
#     "JoshBroslin" : "Thanos",
#     "RobertDJ": "Iron Man",
#     "ChrisEvans": "Capt America"
# }
# print("at the time of creation", avengers)
# others = {"loki": "Tom Hidelston", "Spiderman": "Tom Holland"}
# print("JoshBroslin" in avengers)
# print("loki" in avengers)

# avengers.update(others)
# print("The new updated avengers dictionary: ", avengers)

# print(avengers["loki"])
# print(avengers.get("Spiderman"))

# del avengers["JoshBroslin"]
# print("After deleting thanos", avengers)

# Marvel = avengers.copy()
# print("A marvel production: ", Marvel)

# newtuple = tuple(legends)
# print("My new tuple", newtuple)

# set2 = {"red", "green", "blue"}
# set3 = set("letters")

# print(myset, set2, set3)

# k = {1,2,3,4,5}
# l ={3,4,5,6,7,8}

# m = k.union(l)
# print("The union of k and l sets:", m)
# print("Items in common", k&l)
# print("all items in sets", k | l)
# print(k ==l)

#======SECOND WEEK Session1===================##
# print("==SECOND WEEK CODE==")
# a,b,c = 5,3.2, "hello"
# print(a,b,c)

# current_salary = 1000
# PI = 3.143
# SPEED_OF_LIGHT= 36000000
# FirstName = "Ali"
# lastName = "Aliyu"
# print(current_salary, PI, SPEED_OF_LIGHT,
#       FirstName, lastName)

# print("show me they type of my data:","salary:",
#       type(current_salary), "PI", type(PI), "FirstName",
#         type(FirstName))

# def myFunction():
#     print("My First Function")
#     print("Ronaldo", 7)
#     print("Messi", 14)
# myFunction()   

# def add_numbers(a, b):
#     c = a + b
#     print("Result of adding two numbers", c)

# add_numbers(12,16)

# def my_email(student_id):
#     print(student_id + "@leedstrinity.ac.uk")

# my_email("2608765")

# def greet(name, msg= "Good Morning"):
#     print("Hello", name, msg)

# greet( name= "Ali", msg="Good afternoon")

# u = str(24)
# print("The data type of u us", type(u))

# def Bird(name, specie):
#     print(name, "is a ", specie)

# Bird(specie="Lahore", name= "Pigeon")

# def names(*inputs):
#     print("The youngest in the list is: ", inputs[1])

# names("John", "Henry", "Jummiy", "Ron")


# def sortList(mylist):
#     sortedlist = sorted(mylist)
#     print("The sorted list", sortedlist)

# sortList([34,56,2,7,1,98])
# sortList(["f", "c", "r", "k", "q", "a"])

# squaredFunction =lambda x: x**2
# print("My first lambda function: ",
#        squaredFunction(5))

# def sqaured(x):
#     c =  x ** 2
#     print("My output", c)

# #===========Second week Session 2=====
# print("===========Afternoon Session====")

# x = 120

# if (x > 0):
#     print("X is a positive integer")
# else:
#     print("X is 0 or less than 0, a negative no")

# passing_score = 40
# my_score= 170

# if (my_score >= passing_score):
#     print("I have passed the module with grade", 
#           my_score)

# if "Python" in ["Java", "C", "Kotlin", "Python"]:
#         print("Python in the list")

# print("Even",2%2,"Odd with remainder", 3%2)

# def checkEvenOdd(x):
#     if (x % 2 == 0):
#         print(x, "is even")
#     else:
#         print(x, "is odd")

# checkEvenOdd(15)

# for letter in "programming":
#      print(letter)

# for number in range(0, 10):
#      print(number)

# genre = ["pop", "rock", "jazz"]

# for music in range(len(genre)):
#      print("I like ", genre[music])

# numbers = [6,5,3,8]
# sum = 0
# for val in numbers:
#     sum = sum + val

# print("The sum total is",sum)

# for number in range(20):
#      if (number %2 == 0):
#           print(number, "is even")

# count = 10

# while count > 0:
#      if count == 1:
#           print("Happy New YEar 2027")
#      print(count)
#      count = count - 1

# for val in "string":
#      if val == "n":
#           break
#      print(val)
#=================Session3 Morning======================#
#print("This is week 3")

# class Car:
#     #attributes
#     make = "Mercedez"
#     model = "C-class"
#     year = 2019
#     manual= False
#     colour = "Blue"

# mycar = Car() #instance of class car
# print(mycar.make, mycar.model, mycar.year, 
#       mycar.manual, mycar.colour)

# print("Is the car manual:", mycar.manual)

# mycar.colour =  "green"
# mycar.model = "S-class"

# print("My car option is", mycar.colour, mycar.model)

# mycar2 = Car()
# print(mycar2.make, mycar2.model, mycar2.year, 
#       mycar2.manual, mycar2.colour)

# class vehicle(object):

#     def __init__(self, make, model, year, manual,
#                   colour, speed):
#         self.make = make
#         self.model = model
#         self.year = year 
#         self.manual = manual
#         self.colour = colour
#         self.speed = speed

#     def accelerate(self):
#         print("The car is accelerating at" ,self.speed
#               , "mph")
#         self.speed = self.speed + 30
#         print("The car is moving at" ,self.speed
#                       , "mph")

#     def stop(self):
#         print("Applying breaks")
#         self.speed = self.speed - 15
#         print("The car is moving at" ,self.speed
#                               , "mph")

#     def turnRight(self):
#         print("The car is turning right")

#     def getSpeed(self):
#         print("The current speed :", self.speed, "mph")

#     def getColour(self):
#         print("The colour of the car: ", self.colour)

#     def setTrans(self, trs):
#         self.manual= trs
#         print("Transmission of the car", self.manual)

#     def setYear(self, yr):
#         self.year = yr
#         print("Year :", self.year)

#     def carSound(self):
#         print("Sound of my car {} at full speed".format("vroom vroom"))

#     def carModel(self, model="A6"):
#         self.model = model
#         print(" {} is the new model".format(self.model))

# firstCar = vehicle("Audi","A3", 2020, True, "red", 0)
# secondCar = vehicle("BMW", 320, 2021, True, "black", 0)

# print("Make:", firstCar.make, "model:", firstCar.model,
#       "year:", firstCar.year, "manual:", firstCar.manual,
#       "Colour:", firstCar.colour)

# firstCar.accelerate()
# firstCar.stop()
# firstCar.turnRight()
# firstCar.getSpeed()
# firstCar.getColour()
# firstCar.setTrans("Automatic")
# firstCar.setYear(2026)
# firstCar.carSound()
# firstCar.carModel()

# print("My name is {} , I am {} years old, work with {}".format("John", 21, "ebay"))

##============SESSION 3 AFTERNOON==========
# print("Session 3 afternoon")

# class Employee(object):
#     companyName = "Github"

#     def __init__(self, name, id, salary):

#         self.name  = name
#         self.id = id
#         #self.__salary = salary   no access/modification
#         self.salary = salary

#     def show(self):
#         print("My name is: ", self.name, "with ID:", self.id,
#                "and salary", self.salary)

#     @staticmethod
#     def department(dpt):
#         print("The employee's department is", dpt)

#     @classmethod
#     def placeOfWork(cls, name):
#         print("This is the name of the company", Employee.companyName)
#         Employee.companyName = name
#         print("My new place of work is", Employee.companyName)

#     def setDetails(self, id, salary):
#         print("Current salary", self.salary, "Current_ID", self.id)
#         self.id = id
#         self.salary = salary
#         print("New:","Current salary", self.salary, "Current_ID",self.id)

#     def printEmail(self):
#         print("Employee email:", self.name + "@microsoft.com")


# emp1 = Employee("JohnDoe", "AB555", 1500)
# emp1.show()
# print("Accessing salary from outside",emp1.salary)
# emp1.department("Accounting")
# emp1.placeOfWork("Microsoft")
# emp1.setDetails("ZZ222", 2000)
# emp1.printEmail()

# class Circle(object):

#     def __init__(self, area, size):
#         self.area = area
#         self.size = size

#     def __add__(self, other):
#         return self.area + other.area, self.size + other.size

#     def __sub__(self,other):
#         return self.area - other.area

#     def __truediv__(self,other):
#             return self.area / other.area

#     def __lt__(self,other):
#                 return self.area < other.area
    
# c1 = Circle(14, "small")
# c2 = Circle(10, "large")

# print("Area for C1:", c1.area, "Area for C2:", c2.area)
# print("Addition of two circle areas", c1 + c2)
# print("Subtraction of two circle areas", c1 - c2)
# print("Division of two circle areas", c1 / c2)
# print("Two circles comparison", c1 < c2)

# class Shark(object):

#     def swim(self):
#         print("The shark is swimming")

#     def swimbackwards(self):
#         print("Can't swim backward but can sink backward")

#     def skeleton(self):
#          print("The shark's skeleton is made up cartilage")


# class eelfish(object):

#     def swim(self):
#         print("The eelfish is swimming")

#     def swimbackwards(self):
#         print("Eelfish can swim backward")

#     def skeleton(self):
#          print("The eelfish's skeleton is made up bones")

# s1 = Shark()
# e1 = eelfish()

# for fish in (s1, e1):
#      fish.swim()
#      fish.swimbackwards()
#      fish.skeleton()

# class Nigeria(object):

#     def capital(self):
#         print("The capital of Nigeria is Abuja")
    
#     def language(self):
#         print("English is the official language")

#     def continent(self):
#         print("It is in Africa")

# class France(object):

#     def capital(self):
#         print("The capital of France is Paris")
    
#     def language(self):
#         print("French is the official language")

#     def continent(self):
#         print("It is in Europe")


# c1 = Nigeria()
# c2 = France()

# for country in (c1, c2):
#      country.capital()
#      country.language()
#      country.continent()
# #==========SESSION4_FRIDAY=================
# print("====SESSION 4 FRIDAY MORNING=====")

# class Bird(object):
#     msg2 = "Global variable of Bird's class"

#     def fly(self):
#         message =" The bird is flying" #local variable
#         return message

# sparrow = Bird()
# print(sparrow.msg2)
# #print(sparrow.message)

# class Aircraft(object):

#     def __init__(self, name , model, capacity, speed, engine):
#         self.name = name 
#         self.model =model
#         self.capacity = capacity
#         self.speed = speed
#         self.engine = engine

#     def fly(self):
#         print("The created aircraft can fly")

#     def info(self):
#         print("Make {} and Model {} ".format(self.name, self.model))
#         print("The created aircraft has {} passengers".format(self.capacity))
#         print("Engine Type {} and Speed {}".format(self.engine, self.speed))
        
# class Civilian(Aircraft):

#     def __init__(self, name, model, capacity, speed, engine, wings):
#         super().__init__(name, model, capacity, speed, engine)
#         self.wings = wings
        

#     def passengerSeat(self):
#         print("There are more seats in civilian aircraft")
#         print("Wingspan is {}".format(self.wings))

#     def runwayLength(self, length):
#         print("The runway length for {} {} is {} feet".format(self.name,
#               self.model, length))

   

# Airbus = Civilian("Airbus", "A380", 800, "1000km/h", "Rolls-Royce", "80m")
# Airbus.fly()
# Airbus.passengerSeat()
# Airbus.info()
# Airbus.runwayLength(7250)

# class FighterJet(Aircraft):

#     def runwayLength(self, length):
#             print("The runway length for {} {} is {} feet".format(self.name,
#                   self.model, length))

#     def stealthMode(self):
#         print("The {} {} can operate in stealth mode".format(self.name,
#             self.model))


# f16 = FighterJet("F16", "X34R", 2, "2414 km/h", "Turbo")
# f16.runwayLength(2250)
# f16.info()
# f16.stealthMode()

# class Radio(object):

#     def __init__(self, make, model, channel):
#         self.make = make
#         self.model = model
#         self.channel = channel

#     def tuneChannel(self):
#         print("Tuning my radio to BBC")

# class Camera(object):

#     def __init__(self, name, lens, pixels):
#         self.name = name
#         self.lens = lens
#         self.pixels = pixels

#     def snapMethod(self):
#         print("Parent method for snapping")

# class cellPhone(Radio, Camera):

#     def __init__(self, make, model, channel, name, lens, pixels, year):
#         Radio.__init__(self,make, model, channel)
#         Camera.__init__(self, name, lens, pixels)
#         self.year = year

#     def info(self):
#         print("A childclass of Radio and camera")
#         print("Phone Make {}, Model {}, Channel:{}, Camera Name: {} ".
#               format(self.make, self.model, self.channel, self.name))
#         print("The lens:{}, the pixels: {} and the year{}".format(
#             self.lens, self.pixels, self.year
#         ))


# phone1 = cellPhone("Apple","18 pro", 76.5, "sony", "QLED","4K",2026)
# phone1.snapMethod()
# phone1.tuneChannel()
# phone1.info()

# #===========Afternoon Session 4==
# print("Session 4 Afternoon Friday")

# horses = 33
# print(horses /12, "&&" , type(horses//12))
# print((1+3)**(5-2), (59*60) / 100)  

# a = 1
# b =2
# c = a + b  #ans3
# c = c+ 2    #ans5
# c += 2
# print("testiung +=",c)#7
# c-= 2
# print("testing -=", c)#5
# c/=2
# print("testing div-equal",c)#2.5
# c*=2
# print("testing *=", c)
# c**=2
# print("testing **=", c)

# print("is a greater than b:",a > b)

# e = "hello "
# e+= "world"

# print("This is testing string e", e)

# print("is a lessthan b:",a < b)
# print(" a not equal to b:",a !=b)
# print("is a greater than or equal to b:",a >= b)
# print("is a lessthan or equal b:",a <= b)
# print("is a equal to b in value and type:",a == b)

# a = 2; b=4

# if (a<0) or (b>0):
#     print("Boolean Comparison", a * b)
# else:
#     print("Something is off")

# print(10 and 20)

# print("Testing Not", not a)

# a = 10
# b = 20
# numlist = [1, 2, 3, 4, 5, 20]

# if (a not in numlist):
#     print(a, "is contained in this list")
# else:
#     print("NOT CONTAINED")

# x = 10
# y= 11
# z = 10
# print("X position in CPU memory", id(x))
# print("Y position in CPU Memory", id(y))
# print("Checking for IS", x is y)
# print("Checking or x and z", x is z)

# print("CHecking for IS NOT", x is not y)
# print("Checking for IS NOT", x is not z)
#======Week 5 Session 1 Morning=================
# print("hello world")

# class BankAccount(object):
#     #init class
#     def __init__(self, name, acct_no, sort_code, balance):
#         self.name = name
#         self.acct_no = acct_no
#         self.sort_code = sort_code
#         self.balance = balance

#     #deposit method
#     def deposit(self, amt):
#         print("The current balance is", self.balance)
#         print("I have deposited {} in my account".format(amt))
#         self.balance = self.balance + amt
#         print("My new account balance is", self.balance)


#     def withdraw(self, amt):
#         if self.balance - amt <= 0:
#             print("Insufficient balance")
#             print("Add credits to withdraw")

#         else:    
#             print("The current balance is ", self.balance)
#             print("I am wihtdrawing {} from my acct".format(amt))
#             self.balance = self.balance - amt
#             print("My new balance", self.balance)

#     def getBalance(self):
#         print("Checking my Balance ", self.balance)

#     def info(self):
#         print(" The account holder is", self.name)
#         print("Their acct no {} and sort code {}".format
#               (self.acct_no, self.sort_code))
#         print("The account balance is: ", self.balance)

#     def creatATM(self):
#         print("Card number: 1234 5678 9101 2131")
#         print("EXP MM {} YYYY {}".format(10, 2030))
#         print("CVV 345")
#         print("Name", self.name)

#     def regAddress(self, addr):
#         print("Current address is:", addr )

#     def PhoneNumber(self, num):
#         print("My phone number is", num)

# u1 = BankAccount("John Doe", 123456, "01-01-01", 0)
# print("========Running Acct Deposit====")
# u1.deposit(50)
# print("======Running the debit function===")
# u1.withdraw(40)
# print("====Running the balance====")
# u1.getBalance()
# print("=====Info method=========")
# u1.info()
# print("====Creating ATM CARD")
# u1.creatATM()
# print("===Register Address====")
# u1.regAddress("1 Travelyn Square Leeds LS1 1CX")
# print("==Your Phone  Number=")
# u1.PhoneNumber(11123434)

# print("===BUILDING A PROMPT FOR THE BANK ACCOUNT")

# name = input("Enter Your Name: ")
# acct_no = input("Enter your Account Number: ")
# sort_code = input("Enter your sort code: ")
# balance = float(input("Enter your balance: £"))
# u2 = BankAccount(name, acct_no, sort_code, balance)

# while True:
#     print("\n ====== BANK MENU====")
#     print("1. Depoist")
#     print("2. Withdraw")
#     print("3. Check Balance")
#     print("4. Account Info")
#     print("5. Create ATM Card")
#     print("6. Register Address")
#     print("7. Register Phone Number")
#     print("8. Exit")

#     choice = input("Choose an option (1-8): ")

#     if choice == "1":
#         amount = int(input("Enter Deposit Amount: £"))
#         u2.deposit(amount)

#     elif choice == "2":
#         amount = int(input("Enter withdraw amount: £"))
#         u2.withdraw(amount)

#     elif choice == "3":
#         u2.getBalance()

#     elif choice == "4":
#         u2.info()

#     elif choice == "5":
#         u2.creatATM()

#     elif choice == "6":
#         addr = input("Enter your address")
#         u2.regAddress(addr)

#     elif choice == "7":
#         phone = input("Enter your phone number")
#         u2.PhoneNumber(phone)
        
#     else:
#         print("Thanks for uisng our Bank")
#         exit()

# Week 6 Session1
# print(" =========WEEK6 SESSION 1 =============1")

# import os

# print("The current folder of my python code: ", os.getcwd())
# print("The POSIX interface for intercom:", os.name)
# print("List of files in this folder: ", os.listdir() )
# print("List of files in this folder: ", os.listdir('/') )
# print("The current process ID: ", os.getpid())
# #print("Creating a new folder:", os.mkdir("C:/Users/aws.admin/" \
# #"Documents/com3003/session7"))
# print("=========MATHS PLOT SECTION==")

# import matplotlib.pyplot as plt


# department = ["HR", "IT", "Sales", "Finance"]
# employees =  [ 10,   25,     15,     12    ]

# plt.bar(department, employees, color="red")
# plt.xlabel("Departments")
# plt.ylabel("Employees")
# plt.title("Employee distribution by departments")


# #plt.show()


# ages = [22, 25, 30, 30, 31, 34, 35, 36, 40, 41, 42, 45, 46, 50, 51, 52]

# plt.hist(ages, bins=5, color='lightgreen', edgecolor='black')

# plt.xlabel('Age Range')
# plt.ylabel('Frequency')
# plt.title('Age Distribution')
# #plt.show()

# # Sample data​
# departments = ['HR', 'IT', 'Sales', 'Finance']
# sizes = [10, 25, 15, 12]
# colors = ['gold', 'skyblue', 'lightgreen', 'lightcoral']
# # Create pie chart​
# plt.pie(sizes, labels=departments, colors=colors, autopct='%1.1f%%', startangle=90)
# # Equal aspect ratio ensures pie is drawn as a circle​
# plt.axis('equal')
# plt.title('Employee Percentage by Department')
# # Show chart​
#plt.show()

# x = [1, 2, 3, 4, 5]
# y = [2, 4, 6, 8, 10]
# plt.subplot(2, 2, 1)
# plt.bar(x, y)
# plt.title("Bar Chart")
# plt.subplot(2, 2, 2)
# plt.hist(y)
# plt.title("Histogram")
# #PART 2​
# plt.subplot(2, 2, 3)
# plt.pie(y, labels=x)
# plt.title("Pie Chart")
# plt.subplot(2, 2, 4)
# plt.plot(x, y, marker='o')
# plt.title("Line Graph")
# plt.tight_layout()
#plt.show()

# mynum =[2,3,4,5,6,7,8,9,12]
# print(sum(mynum, 10))

# def addition(n):
#     return n + n

# iter = [1,2,3,4]

# result = map(addition, iter)
# print(list(result))

# import turtle

# screensize = turtle.getscreen()

# oogway = turtle.Turtle()
# oogway.pensize(6)

# oogway.right(90)
# oogway.forward(130)
# oogway.left(60)
# oogway.back(100)
#oogway.color("light green")

#oogway.goto(100,100)


# oogway.fd(100)
# oogway.rt(90)
# oogway.fd(100)
# oogway.rt(90)
# oogway.fd(100)
# oogway.rt(90)
# oogway.fd(100)

# oogway.circle(60)
# oogway.dot(60)

# for steps in range(100):
#     for c in ('blue', 'red', 'green'):
#         oogway.color(c)
#         oogway.forward(steps)
#         oogway.right(30)


# for i in range(50):
#     oogway.forward(50)
#     oogway.right(144)

# colors = ['red', 'purple', 'blue', 'green', 'darkolivegreen', 'darksalmon']

# t = turtle.Pen()
# turtle.bgcolor('black')
# for x in range(360):
#   t.pencolor(colors[x%6])
#   t.width(x/100 + 1)
#   t.forward(x)
#   t.left(59)


# my_wn = turtle.Screen()

# turtle.speed(2)
# for i in range(30):
#     turtle.circle(5*i)
#     turtle.color("red")
#     turtle.circle(-5*i)
#     turtle.color("blue")
#     turtle.left(i)
#turtle.mainloop()


#=======WEEK 6 AFTERNOON SESSION
# print("Week 6 Afternoon")

# import random 

# mylist = ["banana", "orange", "apple"]
# print(random.choice(mylist))

# from random import choice

# classics = [ "Pyramid", "Taj mahal", "China wall", "Colosseum", "Machu Picchu"]

# print("Next year we are going to: ",choice(classics))

# Car= ["Ford", "BMW", "Toyota", "Mercedes-Benz", "Audi", "Puegout", "VW"]

# def pick(): 
#     import random   
#     print("My favourite car brand: ", random.choice(Car))

# pick()

# print("Random float between two nums:", random.uniform(3,10))
# print("testing for randrange", random.randrange(0,100,25))
# print(random.sample([10, 20, 30, 40, 50,6,5,6], k=2))


# from random import choice

# places = [ "Abidjan", "Berlin", "Tokyo",    "Leeds", "Taipea", "Greenland"]
# def pickLocation():
#    return choice(places)

# import re

# word  = "Possibility"
# r = re.findall("s", word)
# print("Number of s in the word: ", word, r)



# str2 = "Hello #Raza!@#$%" 
# print(re.findall(r'\W', str2)) 
# print("How many non alpha-numeric cxts", len(re.findall(r'\W', str2)))
# # Output [' ', '#', '!', '@', '#', '$', '%']​

# target_str = "My student number is 223455"
# res = re.findall(r"\d", target_str)   #(r"\d+", target_str)​

# # extract matching value​

# print(res)

# str1 = "My name is jackson and my salary is 1000$"
# print("str1 length: ", len(str1))
# result = re.fullmatch(r".{41}", str1)
# # print entire match object​

# print(result)

# str1 = "Emma  was born on 12 25" 
# # Match any character ​
# print(re.match(r'.', str1)) # output 'E'

# target_string = "Kai is a baseball player born on June 17, 2003" 
# # Using search() ​

# result = re.search(r'\d{2}', target_string)
# print(result.group()) 


# target_string = "The post code is LS18 5HD"
# res = re.split(r"\s", target_string)
# print("All tokens:", res)
# res = re.sub(r"\s", "-", target_string)
#  # string after replacement: ​
# print(res) 

# import calendar

# print("This is a leap year: ", calendar.isleap(2024))

# yy =  2026
# mm = 11

# print(calendar.month(yy, mm))
# print(calendar.calendar(2026))

# from datetime import date

# halloween = date(2026, 10, 31)

# getYear =  halloween.year
# getMonth = halloween.month
# getDay = halloween.day
# print(getYear, getMonth, getDay)

# print(halloween.isoformat())

# now = date.today()
# print("Today's date: ", now)
# print("Weekday: ",now.weekday())


# from datetime import timedelta
# from datetime import time

# next_day = timedelta(days=1)    #next_day object​
# tomorrow = now + next_day
# print("Tomorrow's date: ", tomorrow)


# print(calendar.day_name[now.weekday()])

# noon = time(3,23,3)
# print(noon, noon.hour, noon.minute, noon.second)

# from datetime import datetime

# currentTime = datetime.now()
# print(currentTime)

# import time

# now = time.time()
# print(now)  #return time in epoch value​
# time.ctime(now)

# print("=====WEEK 7 MORNING SESSION TKINTER 1===")

# import tkinter

# window = tkinter.Tk()
# window.title("My First GUI programme")
# window.minsize(500,300)


# label = tkinter.Label(window, text="I am a Label",font=
#                       "Arial 24 bold", fg="blue", bg="white")
# label.pack()

# button = tkinter.Button(window, text="I am a button")
# button.config(bg="orange", fg="white")
# button.pack()

# myTestEntry = tkinter.Entry(window, width=30)
# myTestEntry.pack()

# checkButton = tkinter.Checkbutton(window, text="yes", bg="orange", fg="white", bd=1)
# checkButton.pack()

# optionList = ["UK", "JAPAN", "SINGAPORE", "MADAGASKAR"]
# tkvar = tkinter.StringVar(window)
# tkvar.set("Select a country")

# tkinter.OptionMenu(window, tkvar, *optionList).pack()

# radioButton1 = tkinter.Radiobutton(text="male", variable="house", value=1)
# radioButton1.pack()
# radioButton2 = tkinter.Radiobutton(text="female", variable="house", value=2)
# radioButton2.pack()

# scrollBar = tkinter.Scrollbar(orient=tkinter.VERTICAL, 
#                               command=tkinter.Scrollbar.set)
# scrollBar.pack()

# frame = tkinter.Frame(window)
# frame.pack()

# bottomframe = tkinter.Frame(window)
# bottomframe.pack( side = tkinter.BOTTOM )

# redbutton = tkinter.Button(frame, text="Red", fg="red")
# redbutton.pack( side = tkinter.LEFT)

# bluebutton = tkinter.Button(frame, text="Blue", fg="blue")
# bluebutton.pack( side = tkinter.RIGHT )
# blackbutton = tkinter.Button(bottomframe, text="Black", fg="black")
# blackbutton.pack( side = tkinter.BOTTOM)

# window.mainloop()


# import tkinter as tk

# root = tk.Tk()
# window_colour= "#0c998b"
# root.config(bg=window_colour)
# root.geometry('400x200')           
# root.resizable(10,10) 

# label = tk.Label(root, text="I am a label widget")
# button = tk.Button(root, text="I am a button")
# label.pack()
# button.pack()
# root.title("TextBox Input")     #title of the window​

# inputFrame = tkinter.LabelFrame(root,  bg=window_colour)
# inputFrame.pack()
# inputFrame.pack(pady=10)   #to add padding vertically​

# name =tkinter.Entry(inputFrame, text="Enter your",width=20).pack()

# def printInput():
#     print("Button Clicked")

# printButton =  tk.Button(text="Print", command=printInput)
# printButton.pack()

# frame = tk.Frame(root)
# tk.Label(frame, text="Pack Demo of side and fill").pack()

# tk.Button(frame, text="A").pack(side=tk.LEFT, fill=tk.Y)
# tk.Button(frame, text="B").pack(side=tk.TOP, fill=tk.X)
# tk.Button(frame, text="C").pack(side=tk.RIGHT,fill=tk.NONE)
# tk.Button(frame, text="D").pack(side=tk.TOP, fill=tk.BOTH)
# frame.pack()

# root.mainloop()

# print("===Session 7 Afternoon====")
# import tkinter as tk

# root = tk.Tk()
# root.geometry('400x200')           
# root.resizable(10,10) 
# frame = tk.Frame(root)
# tk.Label(frame, text="Pack Demo of side and fill").pack()

# tk.Button(frame, text="A").pack(side=tk.LEFT, fill=tk.Y)
# tk.Button(frame, text="B").pack(side=tk.TOP, fill=tk.X)
# tk.Button(frame, text="C").pack(side=tk.RIGHT,fill=tk.NONE)
# tk.Button(frame, text="D").pack(side=tk.TOP, fill=tk.BOTH)
# frame.pack()

# tk.Label (text="Pack Demo of expand").pack()
# tk.Button(text="I do not expand").pack()
# tk.Button(text="I do not fill x but I expand").pack(expand = 1)

# tk.Button(text= "North").pack(anchor=tk.N) 
# tk.Button(text= "East").pack(anchor=tk.E) 
# tk.Button(text= "West").pack(anchor=tk.W) 
# tk.Button(text= "North East ").pack(anchor=tk.NE)
# tk.Button(text="South East").pack(anchor=tk.SE) 
# tk.Button(text= "North West").pack(anchor=tk.NW)


# tk.Button(text= "South West").pack(anchor=tk.SW) 
# tk.Button(text= "South").pack( anchor=tk.S)

# window = tk.Frame(root)
# tk.Button(window, text='Occupy X axis').pack(fill=tk.X)
# tk.Button(window, text='Occupy X axis').pack(fill=tk.X)
# tk.Button(window, text='Occupy X axis').pack(fill=tk.X)
# window.pack()

# Frame = tk.Frame(root)
# tk.Button(window, text='LEFT').pack(side=tk.LEFT)
# tk.Button(window, text='CENTER').pack(side=tk.LEFT)
# tk.Button(window, text='RIGHT').pack(side=tk.LEFT)

# frame.pack()

# window= tk.Tk()
# tk.Label(window, text="Username").grid(row=0, sticky=tk.W)
# tk.Label(window, text="Password").grid(row=1, sticky=tk.W)

# tk.Entry(window).grid(row=0, column=1, sticky=tk.E)
# tk.Entry(window).grid(row=1, column=1, sticky=tk.N)
# tk.Button(window, text="Login").grid(row=2, column=1, sticky=tk.E)


# parent = tk.Tk()
# parent.title('Find & Replace')
# tk.Label(parent, text="Find:").grid(row=0, column=0, sticky='e')
# tk.Entry(parent, width=60).grid(row=0, column=1, padx=2, pady=2, sticky='we', columnspan=9)

# tk.Label(parent, text = "Replace:").grid(row=1, column=0, sticky= tk.W)
# tk.Entry(parent, width=60).grid(row=1, column =1, padx=2, pady=2, sticky= tk.W , columnspan =9)

# tk.Button(parent, text="Find").grid( row=0, column=10, sticky='e' + 'w', padx=2, pady=2)
# tk.Button(parent, text="Find All").grid(row=1, column=10, sticky='e' + 'w', padx=2)

# tk.Button(parent, text="Replace").grid(row=2, column=10, sticky='e' + 'w', padx=2)
# tk.Button(parent, text="Replace All").grid(row=3, column=10, sticky='e' + 'w', padx=2)



# tk.Checkbutton(parent, text='Match whole word only').grid(row=2, column=1, columnspan=4, sticky='w')
# tk.Checkbutton(parent, text='Match Case').grid(row=3, column=1, columnspan=4, sticky='w')

# tk.Checkbutton(parent, text='Wrap around').grid(row=4, column=1, columnspan=4, sticky='w')

# tk.Label(parent, text="Direction:").grid(row=2, column=6, sticky='w')
# tk.Radiobutton(parent, text='Up', value=1).grid(row=3, column=6, columnspan=6, sticky='w')

# tk.Radiobutton(parent, text='Down', value=2).grid(row=3, column=7, columnspan=2, sticky='e')


# ps =tk.Tk()
# tk.Button(ps, text="Absolute Placement").place(x=20, y=10)
# # Relative positioning​
# tk.Button(ps, text="Relative").place(relx=0.8, rely=0.2, relwidth=0.5,  width=10,  anchor=tk.NE)

# root.mainloop()

# print("===WEEK 8 SESSION 1 MORNING===")

# import tkinter as tk

# window = tk.Tk()
# window.geometry('400x200')           
# window.resizable(10,10) 

# tk.Label(window, text="FirstName").grid(row=0)
# tk.Label(window, text="LastName").grid(row=1)

# e1 = tk.Entry(window)
# e2 = tk.Entry(window)
# e1.grid(row=0, column=1)
# e2.grid(row=1, column=1)

# e1.insert(0, "John")
# e2.insert(0, "Doe")
# #e1.get()


# def show_entry():
#     print("First Name:{} \n Last Name:{}".format(e1.get(), e2.get()))
#     #print("Last Name:{}".format(e2.get()))
#     tk.Label(window, text=e1.get() + "\n " + e2.get(), font="Century 15 bold").grid(row=3, column=3)

# Qbutton = tk.Button(window, text="Quit", command=window.quit)
# Qbutton.grid(row=2, column=0)

# Sbutton = tk.Button(window, text="Show", command=show_entry)
# Sbutton.grid(row=2, column=1, sticky=tk.W, pady=4)

# textbox = tk.Text(window, height=12, width=30)
# textbox.grid(row=5, column=1, sticky=tk.W, pady=4)

# password = tk.StringVar()
# passwordEntry = tk.Entry(window, textvariable=password, show="*")
# passwordEntry.grid(row=3, column=1, sticky=tk.W, pady=4)

# window.mainloop()

# import phonenumbers
# x = phonenumbers.parse("+442083661177", None)
# print(x)
# y = phonenumbers.parse("020 8366 1177", "GB")
# print(y)

# a = phonenumbers.is_valid_number(x)
# b=  phonenumbers.is_valid_number(y)
# print("Are these numbers valid:", a, b)
# c=phonenumbers.is_possible_number(x)
# print("Is this number possible:", c)

# x = "02083661177"
# print("National Format: ", x, phonenumbers.PhoneNumberFormat.NATIONAL)
# print("International Format: ", x, phonenumbers.PhoneNumberFormat.INTERNATIONAL)

# print("E164 Format: ", x, phonenumbers.PhoneNumberFormat.E164)

# from phonenumbers import geocoder, carrier, timezone


# check_num = phonenumbers.parse("0431234567", "CH")
# print(geocoder.description_for_number(check_num, "de"))

# my_number = phonenumbers.parse("+40721234567", "RO")
# print(carrier.name_for_number(my_number, "en"))

# gb_number = phonenumbers.parse("+447986123456", "GB")
# print(timezone.time_zones_for_number(gb_number))

# from phonenumbers import geocoder, carrier, timezone

# root =tk.Tk()
# root.title("Phone Number Information")
# root.geometry('400x200')           
# root.resizable(10,10) 

# def printInfo():
#   number=phonenumbers.parse(entry1.get())
#   Carrier = carrier.name_for_number(number, 'en')
#   location = geocoder.description_for_number(number, 'en')
#   Timezone = timezone.time_zones_for_number(number)
#   x = phonenumbers.is_valid_number(number)
#   label2 = tk.Label(root, bg='#2a9d8f', text=number)
#   label2.grid(row=3, column =1, sticky= tk.W)

#   label3 = tk.Label(root, bg='#2a9d8f', text="The Network is : " + Carrier)
#   label3.grid(row=4, column=1, sticky= tk.W)

#   label4 = tk.Label(root, bg='#2a9d8f', text="The location of the number is - " + location)
#   label4.grid(row=5, column=1, sticky= tk.W)

#   label5 = tk.Label(root, bg='#2a9d8f', text= Timezone)
#   label5.grid(row=6, column=1, sticky= tk.W)

#   label6 = tk.Label(root, bg='#2a9d8f', text=("Is the number valid?",x))
#   label6.grid(row=7, column=1, sticky= tk.W)

# entry1=tk.Entry(root, width=15  )
# entry1.grid(row=0,column=1,sticky=tk.W,pady=20,padx=24)
# button1=tk.Button(root,text="submit",command=printInfo)
# button1.grid(row=0,column=2, sticky=tk.E)

# root.mainloop()

# print("===WEEK 8 SESSION 2 AFTERNOON===")

# class Product(object):

#     def __init__(self, brand, price):
#         self.brand = brand
#         self.price = price

# p= Product("Apple", 1000)
# print(p.brand, p.price, p.discount) #attribute error because discount is not defined in the class

# x = [1,2,3] #index error
# print("Accessing index 5:", x[5])

# fp = open("test.txt", "r")
# if fp: #file not found error
#     print("file is opened successfully")

# x = 1 
# y = 0 

# assert(y != 0, "Invalid, denominator cannot be zero")
# print(x / y)

# number = 3
# if number < 0:
    
#     raise ValueError("Invalid number, cannot be negative")

# try:
#     a = 3
#     b = 0
#     c = a / b
#     print("The result is:", c)
# except:
#     print("Error: Division by zero is not allowed.")

# def divide(x, y):
#     try:
#         result = x // y
#         print("Yeah! Your answer is :", result)

#     except ZeroDivisionError:
#         print("Sorry ! You are dividing by zero ")

# divide(7, 0)


# # try:
# #     a = int(input("Enter value of a:"))
# #     b = int(input("Enter value of b:"))
# #     c = a/b

# #     print("The answer of a divide by b:", c)

# # except (ValueError, ZeroDivisionError):
# #     print("Please enter a valid value")


# try:
#     a = 10/0
#     print(a)
# except ArithmeticError:
#      print("This statement is raising an arithmetic exception.")
# else:
#     print("Success.")

# # try:
# #     a = int(input("Enter value of a:"))
# #     b = int(input("Enter value of b:"))
# #     c = a/b
# #     print("The answer of a divide by b:", c)
# # except ValueError:
# #     print("Please enter an integer value")
# # except ZeroDivisionError:
# #     print("Can't divide by zero")
# a = [1, 2, 3]

# try:
#     print("First element = %d" %(a[0]))
#     print("Second element = %d" %(a[1]))
#     # Throws error since there are only 3 elements in array​
#     print("Fourth element = %d" %(a[3]))
# except IndexError:
#     print("Error: Index out of bounds")

# file = None
# try:
#     file = open("file.txt", "r")
#     data = file.read()
#     print(data)
# except FileNotFoundError: 
#     print("File not found")
# finally:
#     if file is not None:
#       file.close()

# try:
#     a = int(input("Enter value of a:"))
#     b = int(input("Enter value of b:"))
#     c = a / b
#     print("The answer of a divide by b:", c)
# except ZeroDivisionError:
#     print("Can't divide with zero")
# finally:
#     print("Inside a finally block")


# try:
#     k = 5//0 # raises divide by zero exception.​
#     print(k)

# # handles zerodivision exception​

# except ZeroDivisionError:
#     print("Can't divide by zero")
# finally:
#     # this block is always executed​

#     # regardless of exception generation.​

#     print('This is always executed')

# try:
#     a = int(input("Enter value of a:"))
#     b = int(input("Enter value of b:"))
#     c = a / b
#     print("a/b = %d" % c)
# except ZeroDivisionError:
#     print("Can't divide by zero")
# else:
#     print("We are in else block ")

# print("===WEEK 9 SESSION 1 MORNING===")

# import requests
# import json

# response = requests.get("http://api.open-notify.org/iss-now.json")
# print("Response Status Code:", response.status_code)
# print("Structured Response JSON:", response.json())
# #print("Raw Response Text:", response.text)

# from datetime import datetime
# time=datetime.fromtimestamp(1795777139)
# print("The time the ISS rover  is moving at:", time)

# response1 = requests.get("http://api.open-notify.org/fake-api")
# print("Unknown resource")
# print("Response Status Code:", response1.status_code)

# print("===ASTROS IN SPACE===")

# def jprint_json(json_data):
#     print(json.dumps(json_data, indent=4, sort_keys=True))

# response3 = requests.get("http://api.open-notify.org/astros.json")
# print("Response Status Code:", response3.status_code)
# print("Structured Response JSON:", response3.json())
# print("Structured Response JSON Pretty Print:")
# jprint_json(response3.json())
# #print("Raw Response Text:", response3.text)







# print("===GET POST PUT PATCH DELETE===")
# # print("===BITCOIN COIN===")
# # bitcoin_api_url =  "https://pro-api.coinmarketcap.com/public-api/v2/simple/price?symbol=BTC,ETH&convert=USD"
# # response2 = requests.get(bitcoin_api_url)
# # print("Response Status Code:", response2.status_code)
# # print("Structured Response JSON:", response2.json())

# api_url = "https://jsonplaceholder.typicode.com/todos/1"
# response4 = requests.get(api_url)
# print("Response Status Code:", response4.status_code)
# print(" GET Structured Response JSON:", response4.json())

# postData = {"userId": 1,"title": "Buy milk","completed": False}
# response5 = requests.post("https://jsonplaceholder.typicode.com/todos", json=postData)
# print("Response Status Code:", response5.status_code)
# print(" POST Structured Response JSON:", response5.json())


# response6 = requests.get("https://jsonplaceholder.typicode.com/todos/10")
# print("Response Status Code:", response6.status_code)   
# print(" GET  Structured Response JSON:", response6.json())

# updateData = {"userId": 1,"title": "Car wash","completed": True}
# response7 = requests.put("https://jsonplaceholder.typicode.com/todos/10", json=updateData)
# print("Response Status Code:", response7.status_code)   
# print(" PUT Structured Response JSON:", response7.json())


# patchData = {"title": "Cleaning and polishing"}
# response8 = requests.patch("https://jsonplaceholder.typicode.com/todos/10", json=patchData)
# print("Response Status Code:", response8.status_code)
# print(" PATCH Structured Response JSON:", response8.json())

# #delete sample

# response9 = requests.delete("https://jsonplaceholder.typicode.com/todos/10")
# print("Response Status Code:", response9.status_code)   
# print(" DELETE Structured Response JSON:", response9.json())

# NASA_API_KEY = "CP6DCLdknH9LTCbCh6PpJ8TcBNbpHHKBmk6pMbMk"

# donki_api_url = "http://api.nasa.gov/DONKI/CMEAnalysis?startDate=2016-09-01&endDate=2016-09-30&mostAccurateOnly=true&speed=500&halfAngle=30&catalog=ALL&api_key=CP6DCLdknH9LTCbCh6PpJ8TcBNbpHHKBmk6pMbMk"
# response10 = requests.get(donki_api_url)
# print("Response Status Code:", response10.status_code)
# print("Structured Response JSON:", response10.json())
# jprint_json(response10.json())

# gms = "https://api.nasa.gov/DONKI/GST?startDate=2016-01-01&endDate=2016-01-30&api_key=CP6DCLdknH9LTCbCh6PpJ8TcBNbpHHKBmk6pMbMk"
# response11 = requests.get(gms)
# print("Response Status Code:", response11.status_code)
# print("Structured Response JSON:", response11.json())
# jprint_json(response11.json())

# print("===WEEK 9 SESSION 2 AFTERNOON===")

# import qrcode

# data = "My name is Jone Doe and I am a software engineer"
# qr_image = qrcode.make(data)
# qr_image.save("my_qrcode.png")

# color_qr = qrcode.QRCode(version=1, box_size=10, border=5)
# color_qr.add_data(data)
# color_qr.make(fit=True)
# img = color_qr.make_image(fill_color="blue", back_color="white")
# img.save("my_colored_qrcode.png")


# from faker import Faker

# fake = Faker()
# print("Fake Name:", fake.name())
# print("Fake Address:", fake.address())

# print("Fake Email:", fake.email())
# print("Fake Phone Number:", fake.phone_number())

# for i in range(5):
#     print("Fake Names:", fake.name())

# print("15 random names from different countries:")
# fakeItalian = Faker(['ja_JP', 'it_IT', 'fr_FR', 'de_DE', 'es_ES', 'en_US'])    
# for name in range(15):
#     print(fakeItalian.name())

# print("===CPU INFORMATION========\n")
# import psutil
# print("My cpu times", psutil.cpu_times())
# print("My cpu counts", psutil.cpu_count())
# print("Idle cpu counts",psutil.cpu_count(logical=False)) #Number of idle CPU ​

# print("My cpu stats",psutil.cpu_stats())        #CPU usage​

# print("My cpu freq",psutil.cpu_freq())
# print("My cpu load",psutil.getloadavg())

# print("===RAM MEMORY INFORMATION========\n")
# print('RAM memory % used:', psutil.virtual_memory()[2])
# print("Available virtual memory", psutil.virtual_memory().available)
# print("My total virtual memory ", psutil.virtual_memory().total)
# print("My virtual memory in kilobyte", psutil.virtual_memory().total /(1024 ** 1))
# print("My virtual memory in megabyte",psutil.virtual_memory().total /1024/1024) 

# print("My virtual memory in gigabyte ",psutil.virtual_memory().total /(1024 ** 3))
# psutil.swap_memory() 


# import pyshorteners
# #invoke the pyshortener object​
# myurl= pyshorteners.Shortener()
# #using the object, call the tinyurl method and pass the link​
# print(myurl.tinyurl.short('https://www.marvel.com/'))

print("===WEEK 10 SESSION 1 MORNING===")

import logging
import coloredlogs, logging

log = logging.getLogger("HotelApp")

coloredlogs.install(level='DEBUG', logger=log)
log.setLevel(logging.DEBUG)
logging.basicConfig(filename='hotel_app.log', level=logging.DEBUG,
             format='%(asctime)s - %(levelname)s - %(lineno)d - %(message)s- %(pathname)s')

log.debug("This is a debug message")
log.info("This is a normal info message") 
log.warning("Use Uppercase for your password")
log.error("Did you divide by zero?")   
log.critical("Internet is down)")

def add(x, y):
    log.debug("Adding %s and %s", x, y)
    log.info("The result of adding x and y is: %s", x + y)
    return x + y

def subtract(x, y):
    log.debug("Subtracting %s from %s", y, x)
    log.warning("X should be higher than y; the result of subtracting x and y is: %s", x - y)
    return x - y

def divide(x, y):
    log.debug("Dividing %s by %s", x, y)
    if y == 0:
        log.error("Cannot divide by zero")
        return None
    log.info("The result of dividing x by y is: %s", x / y)
    return x / y

def makeUpperCase(text):
    log.debug("Converting string to uppercase: %s", text)
    log.info("The uppercase version of the string is: %s", text.upper())
    return text.upper()

def checkTemp(temp):
    log.debug("Checking temperature: %s", temp)
    if temp < 0:
        log.warning("Temperature is below freezing point")
        return ("Temperature is below freezing point", temp)
    elif temp > 100:
        log.warning("Temperature is above boiling point")
        return "Temperature is above boiling point"
    elif temp < 10:
        log.warning("Temperature is below normal range")
        return "Temperature is below normal range"
    else:
        log.info("Temperature is within normal range")
        return "Temperature is within normal range"
add(5, 10)
subtract(10, 5)
divide(10, 0)
checkTemp(-5)
checkTemp(50)
checkTemp(105)