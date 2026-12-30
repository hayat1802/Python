import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("iris.csv")

print(df)


species_count = df['Species'].value_counts()


plt.pie(species_count,labels=species_count.index,autopct='%1.1f%%')

plt.title("Iris Species Distribution")

plt.show()