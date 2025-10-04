import matplotlib.pyplot as plt

categories = ['A','B','C','D','E']
values =[505,1525,527,1112,400]
colors =['red','green', 'blue','orange', 'purple']
plt.bar(categories,values,color=colors)
plt.xlabel('categories')
plt.ylabel('values')
plt.title('Colored Bar Graph')
plt.show()
