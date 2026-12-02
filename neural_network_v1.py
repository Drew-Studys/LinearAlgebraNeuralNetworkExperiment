import numpy as np
inputs = np.array([0.8, -0.4, 0.5])

#Forward Propagation through Matrix Multiplication
def forward(inputs, weights, bias):
#Linear transformation (With Bias Added) y = Wx + b < Preactivation function
	output = (weights @ inputs) + bias

	return output

def randomMatrix():
	My_Tuple = (2, 3)
	weights = np.random.uniform(-1,1,My_Tuple)

	return weights

def randomBias():
	bias_tuple = (2,1)
#	bias = np.random.uniform(-1, 1, bias_tuple)

	bias = np.random.uniform(-1,1,2)
	return bias

#Learning about activation functions and nonlinearity!
#Using tan(h) or a Hyperbolic Tangent: (Documentatiom/Equation I found Below :))
# tanh(x) = (e^x - e^-x) / (e^x + e^-x) 
#Link/Documentation Used here: https://numpy.org/doc/stable/reference/generated/numpy.tanh.html

def actFunction(output):
	postAct = np.tanh(output)

	return postAct
	

bias = randomBias()
weights = randomMatrix()
output = forward(inputs,weights,bias)

postAct = actFunction(output)

print(output)
#print(weights)
#print(bias)

print(postAct)
