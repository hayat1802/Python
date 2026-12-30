import matplotlib.pyplot as plt 
import numpy as np
data=[np.random.normal(0,std,100) for std in range (1,4)]
plt.boxplot (data,vert=True,patch_artist=True)
plt.title("BOX PLOT")
plt.xlabel("Dataset")
plt.ylabel('values')
plt.show()