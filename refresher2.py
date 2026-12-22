import numpy as np 
from numpy.random import default_rng


rng = default_rng(42)

# print(rng.integers(0,2,10000).mean())

rng1 = default_rng(44)

list1 = rng.integers(1,7,100000)
list2 = rng.integers(1,7,100000)

rolls = list1+list2

rolls1 = [x for x in rolls if x == 7]
print(float(len(rolls1)/len(rolls)))

