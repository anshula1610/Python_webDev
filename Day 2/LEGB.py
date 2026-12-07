x="Global"
def outer():
    x="Enclosing"
    def inner():
        x="Local"
        print(x)
    inner()
outer()

#Easy
a=5
def f():
    a=10
    print(a)
f()
print(a)

#Moderate
total=0
def add(n):
    global total
    total=total+n
add(5)
print(total)

#hard
def outer():
    n=1
    def inner():
        nonlocal n
        n=n*3
    inner()
    inner()
    return n
print(outer())