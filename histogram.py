import matplotlib.pyplot as plt
height=[135,140,145,150]
students=[4,12,16,8]
plt.bar(height,students,width=5,edgecolor='black')
plt.xlabel(height)
plt.ylabel(students)
plt.title("Height of students")
plt.show()