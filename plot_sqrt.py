import numpy as np
import matplotlib.pyplot as plt
 
def plot_sqrt_func(): 
     """
     his function plots and calculates sqrt function
        in th range [0,20]
     """
x_values=np.linspace(0,20,100)

y_values=np.sqrt(x_values)

plt.figure(figsize=(10,6))

plt.plot(x_values,y_values, label='$y = \sqrt{x}$)' , color='blue', linewidth=2)

plt.title('graph of y=sqrt(x)')

plt.xlabel('xvalues')
plt.ylabel('y=sqrt(x)')
plt.grid(True)
plt.legend()
plt.show()


if __name__=='__main__':
     plot_sqrt_func()
