
#question 1
# Inheritance and Encapsulation
class Superhero:
    def __init__(self, name, power_level, origin):
        self.name = name
        self._power_level = power_level  # Encapsulated attribute
        self.origin = origin

    def display_info(self):
        print(f"Name: {self.name}")
        print(f"Origin: {self.origin}")
        print(f"Power Level: {self._power_level}")

    def attack(self):
        print(f"{self.name} uses a basic attack!")

    def get_power_level(self):
        return self._power_level

    def set_power_level(self, new_level):
        if 0 <= new_level <= 100:
            self._power_level = new_level
        else:
            print("Power level must be between 0 and 100.")


# Subclass 1
class FlyingHero(Superhero):
    def __init__(self, name, power_level, origin, flight_speed):
        super().__init__(name, power_level, origin)
        self.flight_speed = flight_speed

    def attack(self):
        print(f"{self.name} dives from the sky for a powerful strike!")

    def fly(self):
        print(f"{self.name} flies at {self.flight_speed} km/h!")


# Subclass 2
class TechHero(Superhero):
    def __init__(self, name, power_level, origin, gadgets):
        super().__init__(name, power_level, origin)
        self.gadgets = gadgets

    def attack(self):
        print(f"{self.name} uses advanced tech gadgets to attack!")

    def show_gadgets(self):
        print(f"{self.name}'s gadgets: {', '.join(self.gadgets)}")


# Example usage
if __name__ == "__main__":
    hero1 = FlyingHero("SkyBlazer", 85, "Cloud Kingdom", 500)
    hero2 = TechHero("GearMaster", 90, "Neo City", ["Laser Gun", "Drone", "EMP Shield"])

    hero1.display_info()
    hero1.fly()
    hero1.attack()

    print("\n")

    hero2.display_info()
    hero2.show_gadgets()
    hero2.attack()

    # Encapsulation in action
    hero1.set_power_level(95)
    print(f"Updated power level: {hero1.get_power_level()}")




#question 2
# Polymorphism

class Vehicle:
    def move(self):
        raise NotImplementedError("Subclasses must implement this method.")


class Car(Vehicle):
    def move(self):
        print("Car is driving on the road. 🚗")


class Plane(Vehicle):
    def move(self):
        print("Plane is flying in the sky. ✈️")


class Boat(Vehicle):
    def move(self):
        print("Boat is sailing on the water. 🛥️")


class Train(Vehicle):
    def move(self):
        print("Train is running on the tracks. 🚆")


# Polymorphism in action
def vehicle_move_simulation(vehicles):
    for v in vehicles:
        v.move()


# Create a list of different vehicles
vehicles = [Car(), Plane(), Boat(), Train()]

# Run the simulation
vehicle_move_simulation(vehicles)
