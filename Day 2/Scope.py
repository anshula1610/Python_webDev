def student():
    name="Anshula" #local variable
    age=20
    print(name)
    print(age)

student()

#Global variable
name="Anshula"
def student():
    print(name)

student()
print(name)

#modifying a global variable
x=10

def change():
    global x
    x=20
change()
print(x)

#Non local variable
def outer():
    x=10
    def inner():
        nonlocal x
        x=20
    inner()
    print(x)
outer()