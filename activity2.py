# Base class
class Vehicle:
    def move(self):
        raise NotImplementedError("Subclasses must implement this method")

# Subclass: Car
class Car(Vehicle):
    def move(self):
        print("🚗 Driving on the road")

# Subclass: Plane
class Plane(Vehicle):
    def move(self):
        print("✈️ Flying in the sky")

# Subclass: Boat
class Boat(Vehicle):
    def move(self):
        print("🚢 Sailing on water")

# Subclass: Bicycle
class Bicycle(Vehicle):
    def move(self):
        print("🚴 Pedaling on a path")

# Function that demonstrates polymorphism
def travel(vehicle):
    vehicle.move()

# Create instances of each vehicle
car = Car()
plane = Plane()
boat = Boat()
bicycle = Bicycle()

# Let them move
travel(car)
travel(plane)
travel(boat)
travel(bicycle)
