# Assignment 1: Superhero Management System
# This program creates a superhero class with inheritance and encapsulation


class Superhero:
    """Base class for all superheroes"""

    def __init__(self, name, power, energy):
        """Initialize a superhero with name, power and energy level"""
        self.name = name
        self.power = power
        self.energy = energy
        self.__health = 100  # private attribute for health

    def use_power(self):
        """Use the superhero's special power"""
        if self.energy > 10:
            self.energy = self.energy - 10
            print(f"{self.name} uses {self.power}! Energy remaining: {self.energy}")
        else:
            print(f"{self.name} is too tired to use {self.power}. Need rest!")

    def rest(self):
        """Rest to recover energy"""
        if self.energy < 100:
            self.energy = self.energy + 20
            # make sure energy doesn't go above 100
            if self.energy > 100:
                self.energy = 100
            print(f"{self.name} is resting. Energy now: {self.energy}")
        else:
            print(f"{self.name} already has full energy!")

    def show_stats(self):
        """Display the hero's current stats"""
        print(f"\n--- {self.name}'s Stats ---")
        print(f"Power: {self.power}")
        print(f"Energy: {self.energy}")
        print(f"Health: {self.__health}")
        print("------------------------\n")

    def take_damage(self, damage):
        """Hero takes damage - demonstrates encapsulation"""
        if damage < 0:
            print("Damage cannot be negative!")
            return

        self.__health = self.__health - damage
        if self.__health < 0:
            self.__health = 0
        print(f"{self.name} took {damage} damage! Health: {self.__health}")

        if self.__health == 0:
            print(f"{self.name} has been defeated!")

    def get_health(self):
        """Public method to check health (getter)"""
        return self.__health


# Inheritance - FlyingHero inherits from Superhero
class FlyingHero(Superhero):
    """A superhero that can fly"""

    def __init__(self, name, power, energy, altitude):
        # call parent class constructor
        super().__init__(name, power, energy)
        self.altitude = altitude  # additional attribute for flying heroes
        self.is_flying = False

    def fly(self):
        """Special method only for flying heroes"""
        if self.energy > 15:
            self.is_flying = True
            self.energy = self.energy - 15
            print(
                f"{self.name} is flying at {self.altitude} meters! Energy: {self.energy}"
            )
        else:
            print(f"{self.name} doesn't have enough energy to fly!")

    def land(self):
        """Land back on the ground"""
        if self.is_flying:
            self.is_flying = False
            print(f"{self.name} has landed safely.")
        else:
            print(f"{self.name} is already on the ground.")

    # Polymorphism - overriding parent method
    def use_power(self):
        """Flying heroes use power differently"""
        if self.energy > 8:  # flying heroes use less energy
            self.energy = self.energy - 8
            print(
                f"{self.name} unleashes {self.power} from the sky! Energy: {self.energy}"
            )
        else:
            print(f"{self.name} is too exhausted!")


class SpeedsterHero(Superhero):
    """A superhero with super speed"""

    def __init__(self, name, power, energy, max_speed):
        super().__init__(name, power, energy)
        self.max_speed = max_speed

    def sprint(self):
        """Use super speed to move fast"""
        if self.energy > 12:
            self.energy = self.energy - 12
            print(f"{self.name} runs at {self.max_speed} km/h! Energy: {self.energy}")
        else:
            print(f"{self.name} is moving in slow motion. Too tired!")

    # Polymorphism - different implementation of use_power
    def use_power(self):
        """Speedster heroes have unique power usage"""
        if self.energy > 10:
            self.energy = self.energy - 10
            print(f"{self.name} uses {self.power}  Energy: {self.energy}")
        else:
            print(f"{self.name} needs to recharge!")


# Main program to test the classes
def main():
    print("=== Superhero Management System ===\n")

    # Creating different hero objects
    hero1 = Superhero("Thor", "Lightning Strike", 100)
    hero2 = FlyingHero("Superman", "Wind Blast", 90, 500)
    hero3 = SpeedsterHero("The Flash", "Time Freeze", 85, 1200)

    # Testing regular superhero
    print(">> Testing Regular Superhero <<")
    hero1.show_stats()
    hero1.use_power()
    hero1.use_power()
    hero1.rest()
    hero1.take_damage(30)
    print(f"Current health: {hero1.get_health()}\n")

    # Testing flying hero - demonstrates inheritance
    print(">> Testing Flying Superhero <<")
    hero2.show_stats()
    hero2.fly()
    hero2.use_power()  # polymorphism - different behavior
    hero2.land()
    hero2.rest()

    # Testing speedster hero
    print("\n>> Testing Speedster Superhero <<")
    hero3.show_stats()
    hero3.sprint()
    hero3.use_power()  # polymorphism again
    hero3.sprint()
    hero3.rest()
    hero3.rest()  # trying to rest when already full

    # Demonstrating polymorphism with a list
    print("\n>> Polymorphism Demo - All Heroes Use Powers <<")
    all_heroes = [hero1, hero2, hero3]
    for hero in all_heroes:
        hero.use_power()  # same method name, different behaviors!

    print("\n=== End of Demo ===")


# Run the program
if __name__ == "__main__":
    main()
