name = input("What is your name?")
print(name)
age = input("How old are you?")
print(age)
marks = float(input("What is your score?"))
print(marks)
email = input("What is your email?")
print(email)
print(type(name))
print(type(age))
print(type(marks))
print(type(email))

# operators
def calculate_bonus(marks):
    return marks * 0.01
print(calculate_bonus(marks))
total_marks = marks + calculate_bonus(marks)
print(total_marks)

total_marks = float(input("What is your total marks?"))
if total_marks >= 50:
    print("You have passed!")
else:
    print("You failed")

# grade
if total_marks >= 80 and total_marks <= 100:
    print("You have grade A")
elif total_marks >= 70 and total_marks <80:
    print("You have grade B")
elif total_marks >= 60 and total_marks <70:
    print("You have grade C")
elif total_marks >= 50 and total_marks <60:
    print("You have grade D")
else:
    print("You failed")

class Student:
    def __init__(self, marks):
        self.__marks = marks  # private attribute

    # Getter method
    def get_marks(self):
        return self.__marks

    # Setter method
    def set_marks(self, marks):
        if 0 <= marks <= 100:  # optional validation
            self.__marks = marks
        else:
            raise ValueError("Marks must be between 0 and 100")


student = Student(85)
print(student.get_marks())   # 85

student.set_marks(92)
print(student.get_marks())   # 92



class Student:
    def calculate_fees(self):
        return 0


class regular_students(Student):
    def calculate_fees(self):
        return 5000  # full fees


class scholarship_students(Student):
    def calculate_fees(self):
        return 2000  # discounted fees


# Polymorphism demonstration
students = [
    regular_students(),
    scholarship_students()
]

for student in students:
    print(student.calculate_fees())
# part 8
from validation import validate_email, validate_age, validate_marks, ValidationError

def main():
    user_email = input("Enter your email: ")

    try:
        valid_email = validate_email(user_email)
        print(f"Valid email: {valid_email}")
    except ValidationError as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    main()

def main():
    try:
        age_input = input("Enter your age: ")
        marks_input = input("Enter your marks (0-100): ")

        # Validate using regex-based functions

        valid_age = validate_age(age_input)
        valid_marks = validate_marks(marks_input)

    except ValidationError as ve:
        print(f"Validation Error: {ve}")
    except Exception as e:
        print(f"Unexpected error: {e}")
    else:
        print("\nAll inputs are valid!")
        print(f"Age: {valid_age}")
        print(f"Marks: {valid_marks}")
    finally:
        print("Input validation finished.")

if __name__ == "__main__":
    main()

# try:
#     age = int(input("What is your age?"))
#     if age <= 0:
#         raise ValueError("Age must be greater than 0")
    
    
# students_list = ["John", "Andrew", "Peter"]
# print(students_list)
# print("Enter details for 3 students")
# for i in range(3):
#     print("Name:", students_list[i])
#
# # Encapsulation
# class student:
#     def __init__(self,name,marks):
#         self.name = name
#         self.__marks = marks #private
#
#     def marks(self,marks):
#         if marks >=0 and marks <=100:
#             self.__marks = marks
#             return marks
#         else:
#             print("Invalid marks")
#             print(marks(90))




