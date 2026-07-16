#1.String Slicing
y="Python Programming"
print(y[0:6])

#without start string
print(y[:5])

#without stop string
print(y[6:])

#without start and stop
print(y[:])

#task
#variable declaration

Truth="The sun rises,every morning, reminding us that every ending can be followed by a new beginning."

#1.without start
print(Truth[:28])
#2.without stop
print(Truth[29:])
#3.without start and stop
print(Truth[:])
#4.with start and stop
print(Truth[20:40])

#list

f=[2,3,5,7,11,13,17,19,23,29,31,37,41,43]
print(f[3:7])
print(f[:])
print(f[9:])
print(f[:4])

#step in slicing
z=[10,20,30,40,50,60,70,80,90,100]
print(z[:-1:1])
print(z[2:11:2])
print(z[0:11:3])
print(z[::2])

print(Truth[3:50:2])



#reverse slicing

print(z[::-1])
print(Truth[::-1])

