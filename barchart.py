import matplotlib.pyplot as plt
continents = ["Africa","Asia","Europe","North america","Oceania","South america","Soviet union"]
area=[11.7,10.4,1.9,9.4,3.3,6.9,7.9]
plt.bar(continents,area)
plt.title("areas of continents")
plt.xlabel(continents)
plt.ylabel(area)
plt.show()