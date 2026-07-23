## conditional statements exercise

##prblm1
# num=int(input("Enter the number: "))
# if num>0:
#     print("Number is positive")
# elif num<0:
#     print("Number is negative")
# else:
#     print("Number is zero")

##prblm2
# num1=int(input("Enter the number:"))
# if num1%2>0:
#     print("odd number")
# else:
#     print("Even number")

##prblm3
# Age=int(input("Enter your age:"))
# if(Age<18):
#     print("Not eligible for vote")
# else:
#     print("Eligible for vote")

##prblm4
# num2=int(input("Enter your first number: "))
# num3=int(input("Enter your second number: "))
# if num3>num2:
#     print(f'{num3} is greater')
# else:
#     print(f'{num2} is greater')

##prblm5
# numb1=int(input("Enter your first number: "))
# numb2=int(input("Enter your second number: "))
# numb3=int(input("Enter your thirdd number: "))
# if numb2>numb1:
#     print(f'{numb2} is greater')
# elif numb3>numb2:
#     print(f'{numb3} is greater')
# else:
#     print(f'{numb1} is greater')

##prblm6
# year=int(input("enter the year: "))
# if year%100==0:
#     if year%400==0:
#         print("Year is leap year")
#     else:
#         print("year is non leap year")
# else:
#  if year%4==0:
#     print(f'{year} is leap year')
#  else:
#     print(f'{year} is non leap year')

##prblm7
# vowel=['a','e','i','o','u']
# alph=input("Enter the alphabet: ")
# if alph in vowel:
#     print("letter is vowel")
# else:
#     print("letter is consonant")

##prblm8
# number=int(input("Enter the number: "))
# if number%3==0:
#     if number%5==0:
#       print("number is divisible by 3 and 5")
#     else:
#        print("number is not divisible by 3 and 5")
# else:
#     print("number is not divisible by 3 and 5")

##prblm9
# marks=int(input("Enter your mark: "))
# if marks>=90:
#         print("Grade A")
# elif marks>=80:
#         print("Grade B")
# elif marks>=70:
#         print("Grade C")
# elif marks>=60:
#         print("Grade D")
# else:
#         print("Grade F")

##prblm10
# int1=int(input("Enter the operand1:"))
# int2=int(input("Enter the operand2: "))
# sym=input("Enter the operator: ")
# operations=['+','-','*','/']
# if sym in operations:
#     if sym=='+':
#         print("Sum:",int1+int2)
#     elif sym=='-':
#         print("Difference:",int1-int2)
#     elif sym=='*':
#         print("Product:",int1*int2)
#     elif sym=='/':
#          print("Quotient:",int1/int2)
#     else:
#         print("Invalid symbol") 

##prblm11
# purchase_amount=int(input("Enter the puchase amount:"))
# discount= purchase_amount-0.10
# if purchase_amount>=1000:
#     print(f'Discount is applicable and the payment amount is {discount}')
# else:
#     print("Discount not applicable")

##prblm12
# month=int(input("Enter the month"))
# summer=[4,5,6]
# rain=[7,8,9]
# winter=[12,1]
# autumn=[10,11]
# spring=[2,3]
# if month in summer:
#     print('month is in summer season')
# elif month in winter:
#     print(' month is in winter season')
# elif month in autumn:
#     print(' month is in autumn season')
# elif month in rain:
#     print('month is in monsoon season')
# else:
#     print( 'month is in spring season')

##prblm13
# Mark=int(input("Enter the mark: "))
# if Mark>=35:
#     print("Pass")
# else:
#     print("Fail")

##prblm14
# s=input("enter the letter: ")
# if s.isupper():
#     print("Letter is uppercase")
# else:
#     print("Letter is lowercase")

##prblm15
# integer=int(input("Enter the number: "))
# if integer>0:
#     if integer%2==0:
#         print("Positive even")
#     else:
#         print("Positive odd")
# elif integer<0:
#     print("Negative")
# else:
#     print("Zero")

##while loop exercise

##1.sum of 100 numbers
# i=1
# sum=0
# while i<=100:
#     sum=sum+i
#     print(sum)
#     i+=1 

##2.count between 1-50
# i=1
# while i<=50:
#     print(i)
#     i+=1

##3.sum of even numbers

# i=0
# sum=0
# while i<=50:
#     if i%2==0:
#         sum=sum+i
#         print(sum)
#     i=i+1

##4.sum of odd numbers
# i=0
# sum=0
# while i<=50:
#     if i%2!=0:
#         sum=sum+i
#         print(sum)
#     i=i+1

##5.number of digits
# i=int(input("Enter the number: "))
# count=0
# while i>0:
#     i=i//10
#     count=count+1
# print(count)

##for loop exercises

##1. numbers from 1-10

# for i in range (1,11):
#     print(i)

##2. numbers from 10-1
# a=11
# for i in range(10):
#     a=a-1
#     print(a)


##3.print even numbers from 1-20
# for i in range(1,21):
#     if i%2==0:
#         print(i)

# #4.print odd numbers from 1-20
# for i in range(1,21):
#     if i%2!=0:
#         print(i) 

# #5.multiplication table of 5
# n=5
# for i in range(1,11):
#     print(f'{n}*{i}=',n*i)

##6. 10 multiples of 7
# n=7
# for i in range(1,11):
#     print(f'{n}*{i}=',n*i)

##7.square of numbers from 1 to 10
# for i in range(1,11):
#     print(f'square of {i} is ',i**2)

##8.cube numbers 
# for i in range(1,11):
#     print(f'cube of {i} is ',i**3)

##9.divisible by 5 (1-50)

# for i in range(1,51):
#     if i%5==0:
#         print(i)

##10.print 1-30 except 15
# for i in range(1,31):
#     if i==15:
#         continue
#     else:
#         print(i)

##11. sum of numbers 1-10
# sum=0
# for i in range(1,11):
#     sum+=i
#     print(sum)

##12. sum of even 1-20
# sum=0
# for i in range(0,21):
#     if i%2==0:
#         sum=sum+i
#         print(sum)
##13. sum of odd 1-20
# sum=0
# for i in range(0,21):
#     if i%2!=0:
#         sum=sum+i
#         print(sum)

##14.sum of divisible by 3 from 1-30
# sum=0
# for i in range(1,31):
#     if i%3==0:
#         sum=sum+i
#         print(sum)

##15. sum of 100 natural numbers
# sum=0
# for i in range(1,101):
#     sum=sum+i
#     print(sum)

##16. string each char in new line

# s="Python"
# for letter in s:
#     print(letter)

##17. number of characters in string
# c=input("Enter the string: ")
# print(len(c))

##18.number of vowels 
# vowels={'a','e','i','o','u','A','E','I','O','U'}
# s=input("Enter the string: ")
# count=0
# for char in s:
#     if char in vowels:
#       count+=1
# print(count)

##19.number of consonants
# consonants={'b','c','d','f','g','h','j','k','l','m','n','p','q','r','s','t','v','w','x','y','z','B','C','D','F','G','H','J','K','L','M','N','P','Q','R','S','T','V','W','X','Y','Z'}
# s=input("Enter the string: ")
# count=0
# for char in s:
#     if char in consonants:
#         count+=1
# print(count)

##20.string in reverse using for loop
# s=input("Enter the string: ")
# for i in range(len(s)-1,-1,-1):
#     print(s[i],end="")

##21.print each element of the list
# numbers=[10,20,30,40,50]
# for n in numbers:
#     print(n)

##22.sum of all elements in the list
# numbers=[10,20,30,40,50]
# sum=0
# for n in numbers:
#     sum+=n
# print(sum)

##23.largest element in the list
# numbers=[10,20,30,40,50]
# largest=numbers[0]
# for n in numbers:
#     if n>largest:
#         largest=n
# print(largest)

##24.smallest element in the list
# numbers=[10,20,30,40,50]
# smallest=numbers[0]
# for n in numbers:
#     if n<smallest:
#         smallest=n
# print(smallest)

##25.count how many even and odd numbers in the list
# numbers=[10,20,30,40,50]
# even_count=0
# odd_count=0
# for n in numbers:
#     if n%2==0:
#         even_count+=1
#     else:
#         odd_count+=1
# print(f'Even numbers: {even_count}, Odd numbers: {odd_count}')

##26.print only numbers greater than 50
# numbers=[10,20,30,40,50]
# for n in numbers:
#     if n>50:
#         print(n)

##27.print index and value of each element in the list
# numbers=[10,20,30,40,50]
# for i in range(len(numbers)):
#     print(f'Index: {i}, Value: {numbers[i]}')

##Function
##problem1
# def add(a,b):
#     print(a+b)
# add(2,3)

##problem2
# def mul(a,b,c):
#     print(a*b*c)
# mul(2,3,5)

##problem3
# def name(first,last):
#     print(f'{first} {last}')
# name("Ajith","Stain")

##promblem4
# def avg(a,b,c):
#     print((a+b+c)/3)
# avg(2,3,4)

##problem5
# def area(l,b):
#     print(l*b)
# area(5,6)

##problem6
# def stud(name,age,marks):
#     print(f'Student name is {name} and age is {age} and marks is {marks}')
# stud("Alice", 20, 85)

##problem7(
# def max(a,b):
#     print(f'first number is {a} and second number is {b}')
#     if a>b:
#         print(f'{a} is greater')
#     else:
#         print(f'{b} is greater')
# max(4,5)

##problem8
# def bill(price,quantity):
#     print(f'Price is {price} and quantity is {quantity}')
#     total=price*quantity
#     print(f'Total bill is {total}')
# bill(1000,30)

##problem9
# def concat(word1,word2):
#     print(f'First word is {word1} and second word is {word2}')
#     print(f'Concatenated string is {word1+word2}')
# concat("Hello","World")

##problem10
# def power(base,exponent):
#     print(f'Base is {base} and exponent is {exponent}')
#     print(f'Result is {base**exponent}')
# power(2,5)

##default parameters
##problem1
# def square(n=2):   
#     print(f'The square of {n} is {n**2}')
# square()

##problem2
# def greet(name="Guest"):
#      print(f'Hello, {name}!')
# greet() 

##problem3
# def area(radius=1):
#     pi=3.14
#     area=pi*radius**2
#     print(f'The area of circle with radius {radius} is {area}')
# area()

##problem4
# def discount(price,rate=10):
#     discount_amount=price*rate/100
#     final_price=price-discount_amount
#     print(f'Price is {price} and discount rate is {rate}%')
#     print(f'Discount amount is {discount_amount} and final price is {final_price}') 
# discount(1000)

##problem5
# def power(base,exponent=2):
#     print(f'Base is {base} and exponent is {exponent}')
#     print(f'Result is {base**exponent}')
# power(4)

##problem6
# def display(name,city="Unknown"):
#     print(f'Name is {name} and city is {city}')
# display("Alice")
# display("Bob","New York")

##problem7
# def simple_interest(principal,rate=5,time=1):
#     interest=(principal*rate*time)/100
#     print(f'Principal is {principal}, Rate is {rate}%, Time is {time} years')
#     print(f'Simple Interest is {interest}')
# simple_interest(1000)

##problem8
# def send_message(message,receiver="Admin"):
#     print(f'The message is {message} and the receiver is {receiver}')
# send_message("Hi")

##problem9
# def temperature(celsius=25):
#         fahrenheit=(celsius*9/5)+32
#         print(f'Temperature is {fahrenheit}°F')
# temperature()

##problem10
# def login(username,password="1234"):
#     print(f'Username is {username} and password is {password}')
# login("Aji")

##Mixed problems

##problem1
# def employee(name,salary,bonus=1000):
#     total_salary=salary+bonus
#     print(f'Employee name is {name} and total salary is {total_salary}')
# employee("Aji",5000)

##problem2
# def book_ticket(name,seat_type="General",price=100):
#     total_price=price
#     print(f'Passenger name is {name}, Seat type is {seat_type} and Total price is {total_price}')
# book_ticket("Alice")

#problem3
# def shopping_total(price,quantity=1,tax=5):
#     total_bill=price+tax
#     print(f'Total bill is {total_bill}')
# shopping_total(1000)

##problem4
# def student_grade(name,mark,pass_mark=35):
#     if mark>=pass_mark:
#         print(f'Student {name} has passed with mark {mark}')
#     else:
#         print(f'Student {name} has failed with mark {mark}')
# student_grade("Alice",40)

##problem5
# def car_info(brand, model, year=2024):
#     print(f'Car brand is {brand}, model is {model} and year is {year}')
# car_info("Toyota", "Camry")

##problem6
# def calculate_salary(name, base_salary, bonus=0):
#     total_salary = base_salary + bonus
#     print(f'Employee {name} has a total salary of {total_salary}')
# calculate_salary("John", 5000, 500)

##problem7
# def movie_ticket(name, ticket_type="Regular", price=10):
#     total_price = price
#     print(f'Customer {name} has purchased a {ticket_type} ticket for ${total_price}')
# movie_ticket("Alice")

##problem8
# def restaurant_bill(amount,tip=10,tax=5):
#     total_bill = amount + tip + tax
#     print(f'Total bill is {total_bill}')   
# restaurant_bill(6000)

##problem9
# def user_profile(name, age, city="India"):
#     print(f'User {name} is {age} years old and lives in {city}')
# user_profile("Alice", 30)

##problem10
# def product_price(price,quantity=1,discount=0):
#     total_price = (price * quantity) - discount
#     print(f'Total price is {total_price}')
# product_price(1200, 2, 10)

##Modules and Packages
##problem1
# import math
# print(math.pi)

##problem2
# import math
# num=int(input("Enter the number: "))
# print(math.sqrt(num))

##problem3
# import math
# print(math.pow(5,4))

##problem4
# import math
# input=8.9
# print("ceiling=",math.ceil(input))
# print("floor=",math.floor(input))

##problem5
# import math
# num=int(input("Enter the number: "))
# print(math.factorial(num))

##problem6
# import random
# print(random.randint(1,100))

##problem7
# import random
# print(random.choice(['apple','Orange','Mango','Grapes']))

##problem8
# import datetime
# print(datetime.datetime.now())

##problem9
# import datetime
# print("Time=",datetime.datetime.now().time())

#problem10
