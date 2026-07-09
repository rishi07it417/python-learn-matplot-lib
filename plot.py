import matplotlib.pyplot as plt
import numpy as np

# x values array
x = np.array([1,2,3,4,5,6,7,8])
print(x)

# y values array
y = np.sin(x*np.pi/2)

# Plot and show
plt.plot(x, y)
plt.show()