class Car:
	def __init__ (self, name, color):
		self.name = name
		self.color = color
		
	def show_info (self):
		print (f"This is a {self.name} Car {self.color} Color")
		
car1 = Car("Toyota", "Red")
car2 = Car("Rolls Royels", "White")
car3 = Car("BMW", "Black")

car1.show_info()
car2.show_info()
car3.show_info()