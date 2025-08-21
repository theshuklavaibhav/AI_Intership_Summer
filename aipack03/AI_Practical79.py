import numpy as np
import matplotlib.pyplot as plt
#Plotting with default settings
X = np.linspace(-np.pi, np.pi, 255, endpoint=True)
print("X= ", X)

S =np.sin(X)
C =np.cos(X)

plt.plot(X,S, label='sin curve')
plt.plot(X,C, label='cos curve')
plt.grid(True)
plt.legend(loc="upper left")
plt.show()