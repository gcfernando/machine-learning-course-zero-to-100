import numpy as np
orders = np.array([[2., 3.], [4., 1.]])
prices = np.array([5., 2.])
print((orders @ prices).tolist())
print(np.linalg.norm(prices, 1), round(np.linalg.norm(prices), 6), np.linalg.norm(prices, np.inf))
print(orders.T.tolist())
print(round(np.linalg.det(orders)), np.trace(orders))
assert np.allclose(orders @ np.linalg.inv(orders), np.eye(2))
