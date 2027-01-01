## sudoku logic + puzzle generator
import random, math
import numpy as np

#random number generator
rng = np.random.default_rng()
shuffled = rng.permutation(np.arange(1, 10))
# 3x3 
cell = np.zeros((3,3))
cell_num = [1,2,3,4,5,6,7,9]

m = (cell == 0)
cell[m] = shuffled[:m.sum()]


print(cell,"\n")
#full sudoku puzzle
block = np.block([[cell, cell, cell],
                 [cell,cell,cell],
                 [cell,cell,cell]])
print(block)

