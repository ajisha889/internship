# list=['a','j','i',7,5,1,9]
# print(list)

# list.append('aji7519')
# print(list)

# list.insert(4,'sha')
# print(list)

# list.extend(['a','j','i','s',6,7,9])
# print(list)

# list.pop(7)
# print(list)

# list.remove('aji7519')
# print(list)

# del list[:5]
# print(list)

#tuple
# tup=(2,4,7,'aji')
# print(tup)
# print(tup.index(7))
# print(type(tup))

#set

# se={1,3,5,4,33,33,22,'a','n','den'}
# se.add('aji')
# print(se)
# se.update(['car'])
# print(se)
# se.update('doll')
# print(se)
# se.discard('car')
# print(se)
# se.pop()
# print(se)

# #dictionary
# d={'a':22,'b':23}
# print(type(d))

# print(d['a'])
#  #add element
# d['c']=24
# print(d)
#  #update element
# d['b']="update"
# print(d)
#  #delete element
# d.pop('a')
# print(d)
 ##keys display
# print(d.keys())
# print(d.values())

# #loop
# #while loop

# i=1
# while i<=10:
#     print(i,"hello world")
#     i=i+1
 ##reverse printing
# i=100
# while i>0:
#     print(i)
#     i=i-1
##forward printing
# i=1
# while i<=100:
#     print(i)
#     i+=1

#even numbers

# i=1
# while i<=100:
#     if i%2==0:
#      print(i)
#     i+=1

# i=1
# while i<=100:
#     if i%5==0:
#         print(i)
#     i=i+1

# #tables
# i=int(input("Enter a number: "))
# n=1
# while n<=10:
#     print(f'{i}*{n}=',i*n)
#     n=n+1


# # for loop - finite
# for i in range(1,6):
#     print(i)
    
# name="python"
# for letter in name:
#     print(letter)

# a=['doll','dead','deed','danger','dearth','drench']
# for b in a:
#     print(b)

# a=('doll','dead','deed','danger','dearth','drench')
# for b in a:
#     print(b)

# #dict
# d={"name":"Aji","class":2,"city":"Kaliyal"}


##functions

# #    1)STUDENT ROUTINE
# def wd():
#     print("6:00 WAKEUP")
#     print("9:00 SCHOOL")
#     print("5:00 TUITION")
# def dance():
#     print("8:00 DANCE CLASS")
# def music():
#     print("8:00 MUSIC CLASS")
# def karate():
#     print("8:00 KARATE CLASS")
# x=int(input("enter the day : "))
# if x==1:
#     print("Monday")
#     wd()
#     dance()
# elif x==2:
#     print("Tuesday")
#     wd()
# elif x==3:
#     print("Wednesday")
#     wd()
#     music()
# elif x==4:
#     print("Thursday")
#     wd()
# elif x==5:
#     print("Friday")
#     wd()
#     karate()
# elif x==6:
#     print("Saturday")
#     print("HOLIDAY")
# elif x==7:
#     print("Sunday")
#     print("HOLIDAY")
# else:
#     print("ERROR...TRY AGAIN")

## default function and function with parameters
# def fun(x=2,y=3):
#     print(x+y)
# fun()
# fun(4,5)
##
# def country(name="India"):
#     print(" My Country",name)
# country()
# country("Japan")

##Modules

##OOPS in python

class Car:
    def __init__(self, brand, model, year):
        self.brand = brand
        self.model = model
        self.year = year
    def display_details(self):
        print("Car Brand:", self.brand)
        print("Car Model:", self.model)
        print("Manufacturing Year:", self.year)
car1 = Car("Toyota", "Corolla", 2022)
car2 = Car("Hyundai", "Creta", 2024)
print("Car 1 Details")
car1.display_details()
print("`Car 2 Details")
car2.display_details()



