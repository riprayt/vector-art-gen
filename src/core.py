import numpy as np
import matplotlib.pyplot as plt
import os

def generate_grid(n=5, limit=2):
    x = np.linspace(-limit, limit, n)
    y = np.linspace(-limit, limit, n)
    xv, yv = np.meshgrid(x, y)
    return xv, yv


def apply_transform(xv, yv, matrix):
    x_flat = xv.flatten()
    y_flat = yv.flatten()
    points = np.vstack((x_flat, y_flat))
    transformed = matrix @ points
    tx = transformed[0].reshape(xv.shape)
    ty = transformed[1].reshape(xv.shape)
    return tx, ty

def plot_grid(xv, yv, tx, ty, save_path='outputs/grid_plot.png'):
    os.makedirs(os.path.dirname(save_path), exist_ok=True)
    plt.figure(figsize=(6, 6))

    for i in range(xv.shape[0]):
        plt.plot(xv[i, :], yv[i, :], color='lightgray', linewidth=0.5)
    
    for j in range(xv.shape[1]):
        plt.plot(xv[:, j], yv[:, j], color='lightgray', linewidth=0.5)

    for i in range(tx.shape[0]):
        plt.plot(tx[i, :], ty[i, :], color='blue', linewidth=1)
    
    for j in range(tx.shape[1]):
        plt.plot(tx[:, j], ty[:, j], color='blue', linewidth=1)

    plt.axis('equal')
    plt.savefig(save_path)
    plt.show()

if __name__ == "__main__":
    grid = generate_grid()
    print(grid, "\n")
    print(grid[0], "\n", grid[1])