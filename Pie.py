import matplotlib.pyplot as plt 
Classes=['Class A','Class B','Class C','Class D','Class E']
Values=[10,50,30,10,20]

plt.pie(Values,labels=Classes,autopct='%1.1f%%',startangle=140,colors=['pink','cyan','blue','red','black'])
plt.axis ('equal')
plt.title("PIE CHART")
plt.show()
