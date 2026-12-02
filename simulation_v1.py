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
population = createPopulation(50)

print(len(population))
print(population[0].brain.weights)
print(population[1].brain.weights)
		
def evaluateFitness(creature):
    foodX, foodY = spawnFood()

    for n in range(100):
        creature.move(foodX, foodY)

        if creature.eat(foodX, foodY):
            print("Eaten now there's a new one!")
            foodX, foodY = spawnFood()

    return creature.foodConsumed
#print(evaluateFitness(population[0]))
#print(evaluateFitness(population[1]))

def evaluatePopulation(population):
	for creature in population:
		print(evaluateFitness(creature))


evaluatePopulation(population)


def rankPopulation()
