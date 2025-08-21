#customizing matplotid graphics

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.lines import lineStyles

#plotting with default settings
X = np.linspace(-np.pi, np.pi,255, endpoint=True)
print("X=",X)
S=np.sin(X)
C=np.cos(X)
#plot sine with green continuous line
#of width 15 (Pixels)
plt.plot(X,S,color="red",linewidth=5.0,linestyle="--" ,label='sine curve')

#plot cosine with blue continuous line of width 7 (Pixels)
plt.plot(X,C,color="blue",linewidth=7.0,linestyle="-", label='cosine curve')
#location of legends
plt.legend(loc="upper left")

#set X limits
plt.xlim(-4.0,4.0)

#set x ticks
plt.xticks(np.linspace(-4,4,9,endpoint=True))
#set y limits
plt.ylim(-1.0,1.0)

#set y ticks
plt.yticks(np.linspace(-1.0,1.0,9,endpoint=True))
plt.grid(True)

plt.show()
