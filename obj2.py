class student:
    school = "sunrise school"

    def Introduction(self):
        """a method: a function inside the class . self is the object it is called on"""
        return "hi, i am a student at " + self.school

    def detailed(self):
        return f"my name is {self.name} and i am in grade {self.grade}"

anna = student()
anna.name = input("Enter a name for your student object:")
anna.grade = int(input("Enter a grade for your student object:"))

print(anna.Introduction())
print(anna.detailed())
print(student.detailed(anna))


ryan = student()
ryan.name = "ryan"
ryan.grade = 9
print(ryan.detailed())
