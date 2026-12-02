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

#population = createPopulation(10)

#print(len(population))
#print(population[0].brain.weights)
#print(population[1].brain.weights)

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
	iterations = 0
	for creature in population:
		creature.x, creature.y = np.random.uniform(0,10,2)
		creature.foodConsumed = 0
		creature.energy = 100

	for n in range(100):
		iterations += 1
		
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
#				print("Food consumed!")
				foodLocations.pop(foodIndex)

		if len(foodLocations) == 0:
			break
	return iterations
#	for creature in population:
#		print(creature.foodConsumed)

def getFitness(creature):
	return creature.foodConsumed

def rankPopulation(population):
	rankedPopulation = sorted(population, key=getFitness, reverse=True)

	return rankedPopulation

#evaluatePopulation(population)

#rankedPopulation = rankPopulation(population)

#print("Ranked population:")

#for creature in rankedPopulation:
#	print(creature.foodConsumed)

def selectParents(rankedPopulation):
	topParents = rankedPopulation[0:4]
	return topParents

#returnedParents = selectParents(rankedPopulation)
#print("Number of Parents:", len(returnedParents))

#for creature in returnedParents:
#	print(creature.foodConsumed)
	
def crossover(parent1, parent2):
	offspring = Creature()
	#Pickup here tmr: (Dec 1st)
	for row in range(2):
		for col in range(3):	
			if np.random.random() < 0.5:
				#Using the conditional of np.ranom to decide if it pulls p1 or p2 weights
				offspring.brain.weights[row][col] = parent1.brain.weights[row][col]
			else:
				offspring.brain.weights[row][col] = parent2.brain.weights[row][col]
	for n in range(2):
		if np.random.random() < 0.5:
			offspring.brain.bias[n] = parent1.brain.bias[n]
		else:
			offspring.brain.bias[n] = parent2.brain.bias[n]

	return offspring

#parent1 = returnedParents[0]
#parent2 = returnedParents[1]

#result = crossover(parent1,parent2)

#Testing the offspring conditional for weights:
#print("Parent 1:", parent1.brain.weights)
#print("Parent 2:", parent2.brain.weights)
#print("Offspring:", result.brain.weights)
#Testing the offspring conditional for bias:
#print("Parent 1 Bias:", parent1.brain.bias)
#print("Parent 2 Bias:", parent2.brain.bias)
#print("Offspring Bias:", result.brain.bias)


#More documentation I used: https://numpy.org/doc/stable/reference/random/generated/numpy.random.random.html
def mutation(offspring):

	n = np.random.randint(0,2)
	row = np.random.randint(0,2)
	col = np.random.randint(0,3)
#The mutation rate follows my less than conditional!	
	if np.random.random() <= .10:
		chance = True
	else:
		return offspring

	if chance == True:
		WoB = np.random.random()


	if WoB <= .50:
		offspring.brain.bias[n] = offspring.brain.bias[n] + np.random.uniform(-0.1,0.1)
	else:
		offspring.brain.weights[row][col] = offspring.brain.weights[row][col] + np.random.uniform(-0.1,0.1)
	
	return offspring

#print("Before Mutation:", result.brain.weights)
#print("Before Mutation Bias:", result.brain.bias)

#mutatedOffspring = mutation(result)

#print("After Mutation:", mutatedOffspring.brain.weights)
#print("After Mutation Bias:", mutatedOffspring.brain.bias)


def reproduction(returnedParents):
	a = returnedParents[0] #Parent1
	b = returnedParents[1] #2
	c = returnedParents[2] #3
	d = returnedParents[3] #4
 
	#Creating tuple pairings that I can access later on
	pairings = [(a,b), (c,d), (a,c), (b,d), (a,d), (b,c), (a,b), (c,d), (a,c), (b,d)]

	newPopulation = []
	
	for parent1,parent2 in pairings:
		offspring = crossover(parent1,parent2)
		offspring = mutation(offspring)
		newPopulation.append(offspring)

	
	return newPopulation
	
#newPopulation = reproduction(returnedParents)

#print("New population size:", len(newPopulation))
#print(newPopulation[0].brain.weights)
#print(newPopulation[0].brain.bias)

def populationStats(population):
	totalFood = 0
	populationSize = len(population)
	maxFitness = 0

	for creature in population:
		#Calculating the accumulation of each creatures fitness to total FOOD!!! Yum
		totalFood = totalFood + creature.foodConsumed
		if creature.foodConsumed > maxFitness:
			maxFitness = creature.foodConsumed
	avgFitness = totalFood / populationSize
	foodPercentage = (totalFood / 15) * 100
	
	print("The Population Ate: ", totalFood)
	print("The Average Fitness: ", avgFitness)
	print("Maxium Fitness: ", maxFitness)
	print("Food Consumption: ", round(foodPercentage,2), "%")

def runSimulation(generations):
	population = createPopulation(10)
	
	for generation in range(generations):
		
		#We add one because range starts at 0
		print("Generation: ", generation + 1)
		
		iterations = evaluatePopulation(population)
		populationStats(population)
		print("Iteration Tally: ", iterations)
		print("------------------------------")
		rankedPopulation = rankPopulation(population)
		returnedParents = selectParents(rankedPopulation)
		newPopulation = reproduction(returnedParents)
		
		population = newPopulation
		
runSimulation(100)


