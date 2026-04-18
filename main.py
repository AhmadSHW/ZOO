class Animal:
	def __init__(self, name, age, health = 50,  happiness = 50):
		self.name = name
		self.age = age
		self.health = health
		self.happiness = happiness
	def display_info(self):
		print(f"name: {self.name}, age: {self.age}, health:{self.health}, happiness:{self.happiness}")
	def feed(self):
		self.health += 10
		self. happiness +=10

class Lion(Animal):
	def __init__(self, name, age):
		super().__init__(name, age)
		self.strength = 100  

	def feed(self):
		self.health +=20
		self.happiness +=10
		print(f"{self.name} the lion is eating")




class Tiger(Animal):
	def __init__(self, name, age):
		super().__init__(name, age)
		self.tall = 90 

	def feed(self):
		self.health +=30
		self.happiness +=14
		print(f"{self.name} the tiger is huge")



class Dog(Animal):
	def __init__(self, name, age):
		super().__init__(name, age)
		self.weight = 12

	def feed(self):
		self.health +=40
		self.happiness +=20
		print(f"{self.name} the dog is black")

		
class zoo:
	def __init__(self, zoo_name):
		self.Animal = []
		self.name = zoo_name


	def add_Tiger(self, name, age):
		self.Animal.append(Tiger(name, age))

	def add_Lion(self, name, age):
		self.Animal.append(Lion(name, age))


	def add_Dog(self, name, age):
		self.Animal.append(Dog(name, age))
	
	def print_all_info(self):
		print ("-" * 30, self.name, "-" * 30)
		for animal in self.Animal:
			animal.display_info()


the_zoo = zoo("the zoo")
the_zoo.add_Lion("lion", 8)
the_zoo.add_Tiger("tiger", 4)
the_zoo.add_Dog("dog", 2)

the_zoo.print_all_info()

		









