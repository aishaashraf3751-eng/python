class robot:
    def __init__(self, name, color, battery):
        self.name = name
        self.color = color
        self.battery = battery

    def greet(self):
        return f"Hello, I am {self.name}, my color is {self.color}, and my battery level is {self.battery}%."

robot1 = robot("tom", "red", 80)
print(robot1.greet())

def greet(self):
        return f"Hello, I am {self.name}, my color is {self.color}, and my battery level is {self.battery}%."

robot1 = robot("jerry", "red", 80)
print(robot1.greet())


name = input("Enter the name of your robot: ")


tom_battery = 80
jerry_battery = 90


if name == "tom":
    print(f"Robot Name: {name},  Battery Level: {tom_battery}%")

else:
    print(f"Robot Name: {name},  Battery Level: {jerry_battery}%")
