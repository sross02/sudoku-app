## sudoku logic + puzzle generator
import random, math
import numpy as np

#random number generator
rng = np.random.default_rng(seed=42)

cell = np.zeros((3,3))
cell_num = [1,2,3,4,5,6,7,9]

for x in cell:
    sample = random.sample(cell_num)
    cell[cell == 0] = sample


print(cell,"\n")

block = np.block([[cell, cell, cell],
                 [cell,cell,cell],
                 [cell,cell,cell]])
print(block)

arr_int = rng.integers(1,10)