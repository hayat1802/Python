import matplotlib.pyplot as plt 
import numpy as np
x=np.random.rand(50)
y=np.random.rand(50)
plt.scatter(x,y,color="red",edgecolor="black")
plt.title("SCATTER PLOT")
plt.xlabel("X Axis")
plt.ylabel('Y Axis')
plt.show()