# Base class: Smartphone
class Smartphone:
    def __init__(self, brand, model, storage, battery_level=100):
        self.brand = brand
        self.model = model
        self.storage = storage
        self.__battery_level = battery_level  # Encapsulated attribute

    def make_call(self, number):
        if self.__battery_level > 5:
            print(f"Calling {number} from {self.model}...")
            self.__battery_level -= 5
        else:
            print("Battery too low to make a call.")

    def charge_battery(self, amount):
        self.__battery_level = min(100, self.__battery_level + amount)
        print(f"Battery charged to {self.__battery_level}%")

    def check_battery(self):
        return f"Battery level: {self.__battery_level}%"

    def __str__(self):
        return f"{self.brand} {self.model} with {self.storage}GB storage"

# Child class: SmartphoneWithStylus (inherits from Smartphone)
class SmartphoneWithStylus(Smartphone):
    def __init__(self, brand, model, storage, stylus_type, battery_level=100):
        super().__init__(brand, model, storage, battery_level)
        self.stylus_type = stylus_type

    # Polymorphism: override method
    def make_call(self, number):
        print(f"Using stylus to dial...")
        super().make_call(number)

    def draw(self):
        print(f"Drawing with the {self.stylus_type} stylus on {self.model}")

# Creating objects
basic_phone = Smartphone("Samsung", "Galaxy A10", 64)
stylus_phone = SmartphoneWithStylus("Samsung", "Galaxy Note 20", 128, "S Pen")

# Interacting with objects
print(basic_phone)
basic_phone.make_call("123-456-789")
print(basic_phone.check_battery())

print("\n" + "-"*40 + "\n")

print(stylus_phone)
stylus_phone.make_call("987-654-321")
stylus_phone.draw()
stylus_phone.charge_battery(10)
print(stylus_phone.check_battery())
