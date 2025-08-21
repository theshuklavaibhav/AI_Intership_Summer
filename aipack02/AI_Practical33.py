#Practical-33

import numpy as np

print("Rsult-1: ", np.all( [1,2,3,-4] )  )

print("Rsult-2: ", np.all( [1,2,3,-4,0] ) )

print("Result-3: ", np.any( [1,2,3,4 ] )  )

print("Result-4: ", np.any( [1,2,3,4,0 ] )  )

print("Result-5: ", np.any( [0,0,0,0.,0  ] )  )

print("Result-6: ", np.any( [0,0,0,0,0,-1 ] )  )
