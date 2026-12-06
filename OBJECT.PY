class student:
    print("python read the student blueprint")
    school = "sunrise school"
    grade = 10
    print("class variables grade:", grade)

anna = student()
ryan = student()
print("anna is a", type(anna))

print("annas school:", anna.school, "ryans grade:", ryan.grade)
new_grade = int(input("Enter a new grade for ryan:"))
student.grade = new_grade
print("after changing the class grade, annas grade:", anna.grade, "ryans grade:", ryan.grade)

anna.grade = 12
print("after changing annas grade, annas grade:", anna.grade, "ryans grade:", ryan.grade, "student grade:", student.grade)