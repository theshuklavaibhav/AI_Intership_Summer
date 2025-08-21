import numpy as np
import matplotlib.pyplot as plt

fig =plt.figure()
ax = plt.axes(projection="3d")

z =np.linspace(0,1,100)
x=z*np.sin(25*z)
y = z*np.cos(25*z)

ax.scatter3D(x,y,z,"red")
ax.set_title("3D Line Plot")
plt.show()
