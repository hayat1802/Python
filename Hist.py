import matplotlib.pyplot as plt
import numpy as np
Data=np.random.rand(1000)
plt.hist(Data,bins=8,color='Red',edgecolor='Black')
plt.title("Histogram")
plt.xlabel("X Axis")
plt.ylabel('Y Axis')
plt.show()