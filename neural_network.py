import numpy as np

class NeuralNetwork:
	def __init__(self):
		self.weights = self.randomMatrix()
		self.bias = self.randomBias()	

	def forward(self, inputs):
		preAct = (self.weights @ inputs) + self.bias
		output = self.actFunction(preAct)
		
		return output

	def randomMatrix(self):
		m_tuple = (2,3)
		weights = np.random.uniform(-1,1,m_tuple)
		
		return weights

	def randomBias(self):
		#The tuple isn't needed here I think
		#b_tuple = (2,1)
		bias = np.random.uniform(-1,1,2)
		
		return bias

	def actFunction(self, output):
		postAct = np.tanh(output)

		return postAct

#Calling and creating the two seperate brains:

#brain1 = NeuralNetwork()
#brain2 = NeuralNetwork()

#print("Brain 1 Post Act:")
#print(brain1.forward(inputs))

#print("Brain 2 Post Act:")
#print(brain2.forward(inputs))

#print("Brain 1 Repeat Test:")
#print(brain1.forward(inputs))
