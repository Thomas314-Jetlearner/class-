# class students:
#     def __init__(self,name,age):
#         self.name =name
#         self.age = age

#     def show(self):
#         print(":name " ,self.name)
#         print(":age" ,self.age)


# s1 = students("thomas",12)
# s2 = students("max",11)
# s1.show()
# s2.show()

class cars:
    def __init__(self,brand,make):
        self.brand = brand
        self.make = make

    def showing(self):
        print("-brand ", self.brand)
        print("-make",self.make)
        
car1 = cars("Volkwagon","Beetle")
car2 = cars("mini", "Cooper S")

car1.showing()
car2.showing()