import seaborn as sns
import numpy as np
import matplotlib.pyplot as plt

data=np.array([[3,4,5,3],
              [1,5,6,7],
              [5,6,2,1],
              [3,4,5,6]])

sns.heatmap(data,annot=True,cmap="magma",linewidth=0.5,linecolor="blue")
plt.title("HEATMAP")
plt.show()