# Parent class
class Vehicle:

    def start(self):
        print("Vehicle is starting")

    def stop(self):
        print("Vehicle is stopping")


# Child class
class Car(Vehicle):

    def drive(self):
        print("Car is driving")


car = Car()

car.start()
car.drive()
car.stop()
