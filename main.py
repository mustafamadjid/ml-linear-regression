import numpy as np

x = np.array([2,3,4])
y = np.array([5,2,3])

# print(x)
# print(y)

# print(x.shape)
# print(x.ndim)
# print(x.size)
# print(x.dtype)

# print(x+y)
# print(x-y)
# print(2 * x)
# print(x * y)
# print(np.dot(x,y))

# result = x @ y
result = np.dot(x, y)

print(result)