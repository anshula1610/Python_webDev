def add():
    print("This is outer function")

    def inner():
        print("This is inner function")
    inner()
add()

#accessing variables
def outer():
    name="Anshula"

    def inner():
        nonlocal name
        print("Hello",name)
        name="Shalini"
    inner()
    inner()
outer()