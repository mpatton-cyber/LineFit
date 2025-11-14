import numpy as np
import matplotlib.pyplot as plt
import scipy
from scipy.stats import norm
from fitting_functions import *

data = np.loadtxt("data.csv", delimiter=",", dtype=str)
x = data[1:, 0].astype(np.float32)
y= data[1:, 1].astype(np.float32)
params, params_cov = scipy.optimize.curve_fit(linear, x, y)
slope = params[0]
intercept = params[1]

###Exercise 1
###print(print_equation(slope, intercept, "grams", "centimeters"))
###The equation of the line is: y =  -0.006815886415397543 centimeter/gram x + 6.348913489841854 centimeters

###Exercise 2
plt.figure()
plt.scatter(x, y, label='Data')
plt.plot(x, linear(x, slope, intercept),label='Linear Fit') #change this label if you have a non-linear fit
plt.legend(loc='best')
plt.xlabel("Mass (g)") #change the units as appropriate
plt.ylabel("Amount squished (cm)")  #change the units as appropriate
plt.show()
