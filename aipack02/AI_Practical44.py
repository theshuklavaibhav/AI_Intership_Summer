import numpy as np

original_array = np.array([1,2,3,4,5])


copied_array_method = original_array.copy()
print("copied_array_method = ", copied_array_method )

copied_array_function = np.copy(original_array)
print("copied_array_function = ", copied_array_function)