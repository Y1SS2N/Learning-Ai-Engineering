import numpy as np

N = 20 
grid = np.random.randint(0, 2, size=(N, N)) # Setting up the matrix


# Counting the neighboring cells to each individual cell
def count_neighbors(grid):
    neighbors = sum(
        np.roll(np.roll(grid, dx, axis=0), dy, axis=1)
        for dx in (-1, 0, 1)
        for dy in (-1, 0, 1)
        if not (dx == 0 and dy == 0)
    )
    return neighbors

# Applying the rules to the entire grid
def apply_rules(grid, neighbors):
    survive = (grid == 1) & ((neighbors == 2) | (neighbors == 3))
    born = (grid == 0) & (neighbors == 3)
    return (survive | born).astype(int)


# Printing out the results
for generation in range(20):
    print(f"Generation {generation + 1}")
    print(grid)
  
    neighbors = count_neighbors(grid)
    grid = apply_rules(grid, neighbors)
