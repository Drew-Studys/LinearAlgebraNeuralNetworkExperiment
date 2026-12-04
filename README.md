
# Neural Evolution Simulation

## Project Overview

The goal of this project is to create a simulation in which
creatures make decisions based on their surroundings using
neural networks that evolve through crossover, mutation,
and natural selection.

The simulation is implemented in Python using NumPy on a
Raspberry Pi. Godot visualization is planned for future development.

The environment consists of 10 creatures competing for
15 randomly generated food items. The four most successful
creatures are selected to reproduce and create the next
generation of 10 creatures.

## Mathematical Concepts

- Matrix multiplication
- Linear and affine transformations
- Input and output vectors
- Weight matrices
- Bias vectors
- Nonlinearity and activation functions
- Normalization of input vectors
- Euclidean norms
- Displacement vectors
- Probability and random distributions
- Genetic algorithms
- Fitness evaluation
- Genetic crossover and mutation

## Neural Network Architecture

- 3 sensory inputs
- 2 output neurons
- 6 weights
- 2 biases
- Hyperbolic tangent (tanh) activation function

Forward Propagation:

```text
z = Wx + b
y = tanh(z)
```

Sensory Inputs:

- Normalized X displacement from food
- Normalized Y displacement from food
- Normalized energy (currently constant)

Outputs:

- Movement along the X axis
- Movement along the Y axis

The initial population contains randomized weights and biases.
Subsequent generations inherit these values through crossover
with the possibility of random mutations.

## Simulation Parameters

- Environment dimensions: 10x10
- Population size: 10
- Food items: 15
- Maximum iterations per generation: 100
- A generation ends when all food is consumed or the iteration limit is reached
- Selected parents per generation: 4
- Offspring per generation: 10
- Food does not respawn until the next generation
- Randomized creature starting positions
- Fixed parental pairings

## Genetic Algorithm Parameters

- 50% inheritance probability from either parent per gene
- 10% mutation probability per offspring
- 50% chance of mutating a weight if mutation occurs
- 50% chance of mutating a bias if mutation occurs
- Mutation magnitude between -0.1 and 0.1
- One genetic value modified per successful mutation

## Fitness and Statistics

Individual fitness is determined by the number of food items
consumed by a creature. The simulation records the following
statistics for each generation:

- Total food consumed
- Average population fitness
- Maximum individual fitness
- Food consumption percentage
- Iterations elapsed

The maximum possible average fitness is 1.5.
Three initial 100-generation experiments have been completed.
The results have not demonstrated sustained fitness improvement;
further experimentation and analysis are planned.

## Current Progress

- [x] NumPy implementation
- [x] Input vectors
- [x] Random weight initialization
- [x] Basic forward propagation
- [x] Bias vectors
- [x] Activation functions
- [x] Object-oriented implementation
- [x] Independent neural network objects
- [x] Consistent output testing
- [x] Creature class
- [x] Dynamic environmental inputs
- [x] Creature movement
- [x] Environmental boundaries
- [x] Food generation
- [x] Food consumption
- [x] Shared competitive environment
- [x] Nearest food detection
- [x] Food removal
- [x] Fitness function
- [x] Population evaluation
- [x] Population ranking
- [x] Parent selection
- [x] Weight crossover
- [x] Bias crossover
- [x] Crossover testing
- [x] Weight mutation
- [x] Bias mutation
- [x] Mutation testing
- [x] Fixed parental pairings
- [x] Reproduction
- [x] Generational replacement
- [x] Natural selection across multiple generations
- [x] Generational statistics
- [x] Total food consumption tracking
- [x] Average and maximum fitness tracking
- [x] Food consumption percentage
- [x] Iteration tracking
- [x] Initial 100-generation experiments
- [X] Controlled experiments
- [X] Experimental analysis and graphs
- [ ] Python and Godot integration
- [ ] Visual representation of creatures
- [ ] Visual representation of food

## Future Development Beyond Version 1

- Energy depletion and replenishment
- Starvation and survival mechanics
- Continuous evolution
- Home lab dashboard integration
- Using godot frontend inside my dashboard (software engineering project)
## Development Journal

See [DEVELOPMENT.md](DEVELOPMENT.md) for implementation notes,
challenges, and testing history.

## Documentation Used

https://numpy.org/doc/stable/reference/generated/numpy.tanh.html

https://docs.python.org/3/tutorial/classes.html

https://numpy.org/doc/stable/reference/random/generated/numpy.random.random.html
