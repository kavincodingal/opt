class bird:
    def __init__(self,name,species,color):
        self.name=name
        self.species=species
        self.color=color
    def fly(self):
        print(f"{self.name} is flying")

b1=bird("parrot","psiacine","green")
b1.fly()
b2=bird("sprrow","house bird","brown")
b2.fly()