# Q14. Create a line chart using Matplotlib to display monthly sales data of a company. Add title, labels, legend, and grid for better visualization.
import matplotlib.pyplot as plt
months = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun']
sales = [1500, 1800, 2200, 2000,2500, 3000] 
plt.plot(months, sales, marker='o', label='Sales')
plt.title('Monthly Sales Data')
plt.xlabel('Months')
plt.ylabel('Sales ($)')
plt.legend()
plt.grid()
plt.show()
#output: A line chart will be displayed showing the monthly sales data with appropriate title, labels, legend, and grid.
