class Students():

    name="Omar"
    age=23
    course="Python"

    def __init__(self,a,b):
        print("Hello from the constructor A")
        print(a)
        print(b)


    def display(self):
        print("Hello World from the display function")
        print(self.name)
        print(self.age)
        print(self.course)
    


obj=Students(100,300)

#obj.display()
