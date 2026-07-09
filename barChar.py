import matplotlib.pyplot as plt
import numpy as np
from fontTools.diff import color

# x values array
x = np.array([1,2,3,4,5,6,7,8])
plt.xlabel('X-axis', color='red',fontsize=12)
print(x)

# y values array
y = np.sin(x*np.pi/2)
z = np.cos(x*np.pi/2)
plt.ylabel('Y-axis', color='blue',fontsize=12)

# Plot and show
plt.title('Discreet Sin values', color='Grey',fontsize=12)
plt.bar(x, y, color=['b', 'g', 'r' , 'g'],width=0.3, label='Sin values')

plt.bar(x, z, color=['b', 'g', 'r' , 'g'],width=0.3, label='Cos values')
plt.legend(fontsize=10,  loc="upper center", bbox_to_anchor=(0,1.15), facecolor='grey', edgecolor='black')
plt.show()