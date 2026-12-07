class car:
    def __init__(self,brand,color):
        self.brand=brand
        self.color=color

    def describe(self):
        print(self.color,self.brand)

car1=car("Porche","Black")
car2=car("ferrari","Red")
car1.describe()
car2.describe()
print(car1.brand)

# Human class demonstration
class human:
    def __init__(self,name,age,gender):
        self.name=name
        self.age=age
        self.gender=gender

    def describe(self):
        print(f"name:{self.name}")
        print(f"age:{self.age}")
        print(f"gender:{self.gender}")

human1=human('anshula',21,"F")
human2=human("fatima",22,"F")

#changing the name of the object
human1.name="Papita"
human1.describe()
human2.describe()

#hasattr built-in function 
print(hasattr(human1,"height"))

# car class with the properties model, brand, fuel_type and price and add two methods: one to display cars details and other to calculate the price after 10 percent discount

class Cars:
    def __init__(self,model,brand,fuel_type,price):
        self.model=model
        self.brand=brand
        self.fuel_type=fuel_type
        self.price=price

    def detail(self):
        print(f"model:{self.model}")
        print(f"brand:{self.brand}")
        print(f"fuel_type:{self.fuel_type}")
        print(f"price:{self.price}")

    def discount(self):
        discount=self.price/10
        new_price=self.price-discount
        print(new_price)

car1=Cars("Model 4","Hundai","petrol",600000)
car1.detail()
car1.discount()