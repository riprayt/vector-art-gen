from src import core
import numpy as np

if __name__ == "__main__":
    xv ,yv = core.generate_grid(n=3 ,limit=5)
    print(xv, "\n", yv)

    # Define a transformation matrix
    matrix = np.array([[1, -1], [1, 5]])
    tx, ty = core.apply_transform(xv, yv, matrix)
    print(tx, "\n", ty)

    # Plot the original and transformed grids
    core.plot_grid(xv, yv, tx, ty)

