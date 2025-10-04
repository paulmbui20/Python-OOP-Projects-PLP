# Assignment 2: Transportation System - Polymorphism Challenge
# Different vehicles that move in different ways


class Vehicle:
    """Base class for all vehicles"""

    def __init__(self, name):
        """Initialize vehicle with a name"""
        if not name or name.strip() == "":
            self.name = "Unknown Vehicle"
        else:
            self.name = name
        self.is_moving = False

    def move(self):
        """Basic move method - will be overridden by child classes"""
        print(f"{self.name} is moving...")
        self.is_moving = True

    def stop(self):
        """Stop the vehicle"""
        if self.is_moving:
            print(f"{self.name} has stopped.")
            self.is_moving = False
        else:
            print(f"{self.name} is already stopped.")


class Car(Vehicle):
    """Car that drives on roads"""

    def __init__(self, name, fuel=100):
        super().__init__(name)
        self.fuel = fuel

    def move(self):
        """Cars drive on roads"""
        if self.fuel > 0:
            print(f"🚗 {self.name} is driving on the road! Vroom vroom!")
            self.is_moving = True
            self.fuel = self.fuel - 5
        else:
            print(f"{self.name} is out of fuel! Need to refuel.")

    def honk(self):
        """Cars can honk"""
        print(f"{self.name} says: BEEP BEEP! 📢")

    def refuel(self):
        """Add fuel to the car"""
        self.fuel = 100
        print(f"{self.name} has been refueled!")


class Plane(Vehicle):
    """Plane that flies in the sky"""

    def __init__(self, name, altitude=0):
        super().__init__(name)
        self.altitude = altitude

    def move(self):
        """Planes fly through the air"""
        self.altitude = 10000  # flying altitude
        print(f"✈️ {self.name} is flying through the sky at {self.altitude} feet!")
        self.is_moving = True

    def takeoff(self):
        """Plane takes off"""
        if self.altitude == 0:
            print(f"{self.name} is taking off... 🛫")
            self.altitude = 5000
        else:
            print(f"{self.name} is already in the air!")

    def land_plane(self):
        """Plane lands"""
        if self.altitude > 0:
            print(f"{self.name} is landing... 🛬")
            self.altitude = 0
        else:
            print(f"{self.name} is already on the ground.")


class Boat(Vehicle):
    """Boat that sails on water"""

    def __init__(self, name, passengers=0):
        super().__init__(name)
        self.passengers = passengers

    def move(self):
        """Boats sail on water"""
        print(f"🚤 {self.name} is sailing across the water! Splash splash!")
        self.is_moving = True

    def anchor(self):
        """Drop anchor to stay in place"""
        if self.is_moving:
            print(f"{self.name} drops anchor and stops. ⚓")
            self.is_moving = False
        else:
            print(f"{self.name} already has anchor down.")

    def board_passengers(self, num):
        """Add passengers to the boat"""
        if num < 0:
            print("Cannot have negative passengers!")
            return
        self.passengers = self.passengers + num
        print(f"{num} passengers boarded. Total: {self.passengers}")


class Bicycle(Vehicle):
    """Bicycle powered by pedaling"""

    def __init__(self, name, gears=1):
        super().__init__(name)
        self.gears = gears
        self.current_gear = 1

    def move(self):
        """Bicycles are pedaled"""
        print(f"🚴 {self.name} is pedaling along! Ring ring!")
        self.is_moving = True

    def change_gear(self, gear):
        """Change bicycle gear"""
        if gear < 1 or gear > self.gears:
            print(f"Invalid gear! Must be between 1 and {self.gears}")
        else:
            self.current_gear = gear
            print(f"Shifted to gear {self.current_gear}")

    def ring_bell(self):
        """Ring the bicycle bell"""
        print(f"{self.name} rings bell: Ring ring! 🔔")


class Train(Vehicle):
    """Train that runs on tracks"""

    def __init__(self, name, cars=5):
        super().__init__(name)
        self.cars = cars

    def move(self):
        """Trains run on tracks"""
        print(f"🚂 {self.name} is chugging along the tracks! Choo choo!")
        self.is_moving = True

    def blow_whistle(self):
        """Train blows its whistle"""
        print(f"{self.name} blows whistle: WHOOO WHOOO! 🎺")


# Main program
def main():
    print("=== Transportation System Demo ===\n")

    # Create different types of vehicles
    car = Car("Red Sports Car")
    plane = Plane("Jumbo Jet")
    boat = Boat("Ocean Cruiser")
    bike = Bicycle("Mountain Bike", gears=21)
    train = Train("Express Train")

    # Store all vehicles in a list
    vehicles = [car, plane, boat, bike, train]

    # Polymorphism demonstration - same method, different behaviors!
    print(">> Polymorphism Demo: All vehicles moving <<\n")
    for vehicle in vehicles:
        vehicle.move()  # Each vehicle moves differently!
        print()

    print("\n>> Testing Individual Vehicle Features <<\n")

    # Car specific features
    print("--- Car Test ---")
    car.honk()
    car.move()
    car.move()
    car.stop()
    print()

    # Plane specific features
    print("--- Plane Test ---")
    plane.takeoff()
    plane.move()
    plane.land_plane()
    print()

    # Boat specific features
    print("--- Boat Test ---")
    boat.board_passengers(10)
    boat.move()
    boat.anchor()
    print()

    # Bicycle specific features
    print("--- Bicycle Test ---")
    bike.ring_bell()
    bike.change_gear(5)
    bike.move()
    bike.change_gear(25)  # testing invalid gear
    print()

    # Train specific features
    print("--- Train Test ---")
    train.blow_whistle()
    train.move()
    train.stop()
    print()

    # Another polymorphism example - stopping all vehicles
    print(">> Stopping All Vehicles <<\n")
    for vehicle in vehicles:
        vehicle.stop()

    print("\n=== End of Demo ===")

    # Edge case testing
    print("\n>> Edge Cases Testing <<\n")

    # Test empty name
    test_vehicle = Vehicle("")
    print(f"Vehicle with empty name: {test_vehicle.name}")

    # Test negative passengers
    test_boat = Boat("Test Boat")
    test_boat.board_passengers(-5)

    # Test out of fuel car
    empty_car = Car("Empty Car", fuel=0)
    empty_car.move()
    empty_car.refuel()
    empty_car.move()


# Run the program
if __name__ == "__main__":
    main()
