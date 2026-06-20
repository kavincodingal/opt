class student:
    def __init__(self,name,age):
        self.name=name
        self.age=age
    def display(self):
        print(f"name : {self.name}")
        print(f"age : {self.age}")
s1=student("lucas",17)
s1.display()
s2=student("alice",21)
s2.display()