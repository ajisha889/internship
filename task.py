name=input("Enter your Name:")
mark1=int(input("Enter mark1:"))
mark2=int(input("Enter mark2:"))
mark3=int(input("Enter mark3:"))
print("---------------Report-----------")
print("Name:",name)
Total= mark1+mark2+mark3
print("Total:",Total)
avg=Total//3
print(f"Average:{avg} %")

if avg>50:
    print("Result : Pass")
else:
    print("Result : Fail")

