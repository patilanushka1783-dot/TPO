'''#simple person class

class Person :
    dept = "comp"

    def __init__(self,name, age):
        self.name = name
        self.age = age

    def getAge(self):
        return self.age    

p1 = Person("Anushka",10)
p_name = p1.name
print("Name =",p_name)

p_age =p1.getAge()
print("Age" , p_age)'''

'''class Circle:

    def calculate_area(self, radius):
        area = 3.14 * radius * radius
        return area'''


'''# Create object
c = Circle()

# Take radius input from user
r = float(input("Enter the radius: "))

# Calculate and display area
result = c.calculate_area(r)

print("Area of Circle:", result)'''


class Course_info:
    collegeName = "sarswati"

    def __init__(self, course_name, duration):
      self.course_name = course_name
      self.duration = duration
      
    def showInfo(self):
        print(f"My course is {self.course_name} of duration {self.duration} at {Course_info.collegeName}")

c1 = Course_info("Python", 6)
c1.showInfo()

