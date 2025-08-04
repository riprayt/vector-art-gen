# Vector Art Generator

Turns matrices into abstract geometric art by transforming a square grid. Great for visualizing linear algebra applications.

## Preview

![sample output](image.png)

---

## Features

- Generate evenly spaced 2D grids
- Apply linear transformations (rotate, shear, scale) via 2×2 matrices
- Visualize both original and transformed grids with Matplotlib library
- Save art to `outputs/vector_art.png`

---

## Installation

1. **Clone the repo**

   ```sh
   git clone https://github.com/riprayt/vector-art-gen.git
   cd vector-art-gen
   ```

2. **Create the environment**

   ```sh
   conda env create -f environment.yml
   conda activate vector-art
   ```

---

## Usage

**Run the generator:**

```sh
python main.py
```

This will:
- Build a grid
- Apply the matrix defined in `main.py`
- Save the resulting PNG to `outputs/vector_art.png`

---

## Customize

- Change `n` (grid density) or `limit` (grid size) in `generate_grid()`
- Modify the transformation matrix (e.g., rotation, scale, shear) in `main.py`
- Experiment with random matrices for unique art each run

---

## Project Structure

```
vector-art-gen/
├── src/
│   └── core.py         # grid generation, transform, plotting
├── outputs/            # generated art images
├── main.py             # entry point
├── environment.yml     # conda environment
├── .gitignore
└── README.md
```

---

## Next Steps (Future Ideas)

- Add CLI flags (e.g., `--matrix 1 0 0 1`)
- Streamlit web UI with sliders for matrix values
- Animated transformations (GIF output)
- Random daily art via GitHub Actions
