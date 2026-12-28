import numpy as np
salaries = np.array([15000, 22000, 18000, 30000, 25000])
print(np.sum(salaries))
print(np.mean(salaries))
print(np.median(salaries))
print(np.max(salaries))
print(np.min(salaries))
print(salaries[salaries>20000])