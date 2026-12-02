from creature import Creature
import numpy as np

def spawnFood():
	foodLocation = np.random.uniform(0,10,2)

	return foodLocation

def createPopulation(size):
	population = []

	for n in range(size):
		population.append(Creature())

	return population

population = createPopulation(10)

print(len(population))
print(population[0].brain.weights)
print(population[1].brain.weights)

def createFood(amount):
	foodLocations = []

	for n in range(amount):
		foodLocations.append(spawnFood())

	return foodLocations

def nearestFoodIndex(creature, foodLocations):
	shortestDistance = float("inf")
	nearestIndex = 0

	for n in range(len(foodLocations)):
		foodX, foodY = foodLocations[n]

		dx = foodX - creature.x
		dy = foodY - creature.y

		distance = np.linalg.norm([dx, dy])

		if distance < shortestDistance:
			shortestDistance = distance
			nearestIndex = n

	return nearestIndex

#print(evaluateFitness(population[0]))
#print(evaluateFitness(population[1]))

def evaluatePopulation(population):
	foodLocations = createFood(15)

	for creature in population:
		creature.x, creature.y = np.random.uniform(0,10,2)
		creature.foodConsumed = 0
		creature.energy = 100

	for n in range(100):

		turnOrder = population.copy()
		np.random.shuffle(turnOrder)

		for creature in turnOrder:

			if len(foodLocations) == 0:
				break

			foodIndex = nearestFoodIndex(creature, foodLocations)
			foodX, foodY = foodLocations[foodIndex]

			creature.move(foodX, foodY)

			foodIndex = nearestFoodIndex(creature, foodLocations)
			foodX, foodY = foodLocations[foodIndex]

			if creature.eat(foodX, foodY):
				print("Food consumed!")
				foodLocations.pop(foodIndex)

		if len(foodLocations) == 0:
			break

	for creature in population:
		print(creature.foodConsumed)

def getFitness(creature):
	return creature.foodConsumed

def rankPopulation(population):
	rankedPopulation = sorted(population, key=getFitness, reverse=True)

	return rankedPopulation

evaluatePopulation(population)

rankedPopulation = rankPopulation(population)

print("Ranked population:")

for creature in rankedPopulation:
	print(creature.foodConsumed)

def selectParents(rankedPopulation):
	topParents = rankedPopulation[0:4]
	return topParents

returnedParents = selectParents(rankedPopulation)
print("Number of Parents:", len(returnedParents))

for creature in returnedParents:
	print(creature.foodConsumed)
	
def crossover(parent1, parent2):
	offspring = Creature()
	#Pickup here tmr:
parent1 = returnedParents[0]
parent2 = returnedParents[1]
