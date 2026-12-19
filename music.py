from abc import ABC, abstractmethod

class Instrument(ABC):
    def __init__(self, name, color):
        self.name = name
        self.color = color

    def display(self):
        print(f"Name: {self.name} | Color: {self.color}")

    @abstractmethod
    def speak(self):
        pass
   
class Guitar(Instrument):
    def __init__(self, name, color, sound):
        super().__init__(name, color)
        self.sound = sound
        
    def speak(self):
        print(f"Sounds like: {self.sound}")

    def display(self):
        print(f"Name: {self.name} | Color: {self.color} | Sounds like: {self.sound}")

class Drums(Instrument):
    def __init__(self, name, color, sound):
        super().__init__(name, color)
        self.sound = sound

    def speak(self):
        print(f"Sounds like: {self.sound}")

    def display(self):
        print(f"Name: {self.name} | Color: {self.color} | Sounds like: {self.sound}")

print("we have two instruments: drums and guitars")


instrument_name = input("choose an instrument: ").strip()

if instrument_name == "guitar":
    g = Guitar("Guitar", "Brown", "ting ring ting")
    g.display()
elif instrument_name == "drums":
    d = Drums("Drums", "Black", "dhum dhum dhum")
    d.display()
else:
    print("Unknown instrument.")

         




