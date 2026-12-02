from neural_network import NeuralNetwork
import numpy as np


class Creature:
	def __init__(self):
		self.x = 0
		self.y = 0
		
		self.energy = 100
		self.foodConsumed = 0

		self.brain = NeuralNetwork()


	def sense(self, foodX, foodY):
		relativeX = (foodX - self.x) /10
		relativeY = (foodY - self.y) /10
		energy = self.energy / 100

		inputs = np.array([relativeX, relativeY, energy])

		return inputs

	def move(self, foodX, foodY):
		inputs = self.sense(foodX, foodY)
		
		output = self.brain.forward(inputs)
#Using np clip to restrict the values to the area so the creature won't go out of bounds!
#Documentation: 
#https://numpy.org/doc/stable/reference/generated/numpy.clip.html		
		self.x = self.x + output[0]
		self.y = self.y + output[1]
		
		#Clipping the values:
		self.x = np.clip(self.x, 0, 10)
		self.y = np.clip(self.y, 0, 10)

#I use this next function to decide if the organism is close enough to eat the food (unit of 1 away)
#Using the Euclidean Norm and it's documentation: 
#https://numpy.org/doc/stable/reference/generated/numpy.linalg.norm.html
	def eat(self, foodX, foodY):
		nonNormRelX = foodX - self.x
		nonNormRelY = foodY - self.y
		
		inArray = np.array([nonNormRelX, nonNormRelY])
		E = np.linalg.norm(inArray)
		
		if E <= 1:
			self.foodConsumed = self.foodConsumed + 1
			return True
		else:
			return False			

		
creature1 = Creature()
creature2 = Creature()

#for n in range(30):
 #               creature1.move(8,4)
  #              print(creature1.x, creature1.y)
#print(creature1.eat(8, 4))
#print(creature1.foodConsumed)

#print(creature1.eat(0, 1))
#print(creature1.foodConsumed)
