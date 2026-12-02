Development Journal
November 28–29, 2026 — Neural Network
What I Accomplished
- Set up a Python virtual environment and installed NumPy.
- Implemented a 2x3 weight matrix, a three-element input vector, and a two-element bias vector.
- Implemented forward propagation using matrix multiplication and the tanh activation function.
- Created a NeuralNetwork class and tested independent neural network objects.
- Verified that identical inputs produced consistent outputs for the same network.
What I Learned
- NumPy arrays, matrix dimensions, and the @ operator.
- Linear and affine transformations, bias vectors, and activation functions.
- Object-oriented programming, instance attributes, variable scope, and return values.
November 30, 2026 — Creature Mechanics and Environment
What I Accomplished
- Created a Creature class containing its own neural network, position, energy, and food consumption attributes.
- Implemented normalized sensory inputs and movement based on neural network outputs.
- Used the Euclidean norm to calculate the distance between creatures and food.
- Implemented environmental boundaries using np.clip().
- Restructured the simulation from individual fitness testing into a shared environment of 10 creatures competing for 15 food items.
- Implemented nearest food detection, food removal, population ranking, and selection of the four highest-performing creatures.
What I Learned
- Displacement vectors, normalization, and Euclidean distance.
- Iterating through lists of objects, sorting objects, and list slicing.
- Separating responsibilities between functions and evaluating individual fitness.
Problems I Encountered
My original fitness function checked for food consumption after 100 movements rather than after each movement. After correcting the indentation, the creatures successfully began consuming food.
December 1, 2026 — Genetic Algorithm and Statistics
What I Accomplished
- Implemented crossover with a 50% chance of inheriting each weight or bias from either parent.
- Implemented a 10% mutation probability per offspring. If mutation occurs, one randomly selected weight or bias is modified by a value between -0.1 and 0.1.
- Independently tested weight and bias crossover and mutation.
- Implemented fixed parental pairings to produce 10 offspring from the four selected parents. Each parent participates in five pairings.
- Implemented a generational loop that evaluates, ranks, selects, and replaces the population with its offspring.
- Implemented tracking for total food consumed, average fitness, maximum fitness, food consumption percentage, and elapsed iterations.
- Cleaned up testing output and backed up the project directory.
What I Learned
- Accessing and modifying individual elements within matrices and vectors.
- Using random probabilities and integer indices to implement genetic variation.
- Tuple unpacking, fixed parental pairings, and passing objects between functions.
- Using accumulators and conditionals to calculate population statistics.
- The difference between returning from a function and breaking out of a loop.
Problems I Encountered
I encountered issues with matrix indexing, variable scope, and indentation while implementing crossover, mutation, and the generational loop. I resolved these issues by testing each function before connecting it to the simulation.
Initial Experimental Findings
I completed three 100-generation experiments, totaling 3,000 creature evaluations. Average fitness fluctuated throughout the experiments without demonstrating consistent improvement.

In the third experiment, the first generation consumed 8 out of 15 food items, while the final generation consumed 11. This represents a 37.5% increase between those two generations, but does not establish sustained improvement.

Potential limitations include the mutation probability, randomized environments, and the possibility of losing successful combinations of weights and biases during crossover.
Next Steps
- Compare different mutation probabilities and a randomized population without evolution.
- Collect and graph experimental results.
- Analyze the mathematical model and its limitations.
- Complete my presentation and written report.
Future Development
- Godot visualization and home lab dashboard integration.
- Continuous simulation across generations.
- Energy depletion, replenishment, and survival mechanics.
