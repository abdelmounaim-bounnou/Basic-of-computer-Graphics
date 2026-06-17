# Computer Graphics Algorithms in Python

A small educational Python project that demonstrates classic raster graphics algorithms on a pixel-based `tkinter` canvas. The project includes line drawing, circle and ellipse drawing, polygon filling, triangle rasterization, flood fill, and boundary fill implementations.

The code is useful for learning how low-level computer graphics algorithms convert mathematical shapes into individual pixels.

## Features

- Pixel-level drawing through a simple `FrameBuffer` abstraction
- DDA line drawing
- Bresenham line drawing
- Bresenham circle drawing
- Midpoint circle drawing
- Bresenham ellipse drawing
- Midpoint ellipse drawing
- Barycentric triangle filling
- Scanline polygon filling
- Flood fill with 4-connectivity or 8-connectivity
- Boundary fill with 4-connectivity or 8-connectivity
- Optional animation delay for visualizing each algorithm step-by-step

## Project Structure

```text
.
├── framebuffer.py              # Pixel buffer wrapper around a tkinter Canvas
├── dda.py                      # DDA line drawing algorithm
├── bresenham_line.py           # Bresenham line drawing algorithm
├── bresenham_circle.py         # Bresenham circle drawing algorithm
├── midpoint_circle.py          # Midpoint circle drawing algorithm
├── bresenham_ellipse.py        # Bresenham ellipse drawing algorithm
├── midpoint_ellipse.py         # Midpoint ellipse drawing algorithm
├── barycentric_triangle.py     # Triangle filling using barycentric/edge functions
├── scanline_fill.py            # Polygon filling using the scanline algorithm
├── flood_fill.py               # Flood fill algorithm
└── boundary_fill.py            # Boundary fill algorithm
```

## Requirements

- Python 3.x
- `tkinter`, which is included with most standard Python installations

No third-party packages are required.

On some Linux systems, you may need to install Tkinter separately:

```bash
sudo apt install python3-tk
```

## Getting Started

Clone the repository:

```bash
git clone https://github.com/your-username/your-repository-name.git
cd your-repository-name
```

Run your own demo script using the provided algorithm modules.

## Example Usage

Create a file named `demo.py`:

```python
import tkinter as tk

from framebuffer import FrameBuffer
import dda
import bresenham_line
import bresenham_circle
import midpoint_circle
import bresenham_ellipse
import midpoint_ellipse
import barycentric_triangle
import scanline_fill
import flood_fill
import boundary_fill

WIDTH, HEIGHT = 500, 400

root = tk.Tk()
root.title("Computer Graphics Algorithms")

canvas = tk.Canvas(root, width=WIDTH, height=HEIGHT, bg="white")
canvas.pack()

fb = FrameBuffer(canvas, WIDTH, HEIGHT)

# Draw lines
dda.draw_line(fb, 20, 20, 200, 80, color="red", delay=1)
bresenham_line.draw_line(fb, 20, 50, 250, 160, color="black", delay=1)

# Draw circles
bresenham_circle.draw_circle(fb, 120, 220, 50, color="blue", delay=1)
midpoint_circle.draw_circle(fb, 260, 220, 50, color="green", delay=1)

# Draw ellipses
bresenham_ellipse.draw_ellipse(fb, 380, 120, 70, 35, color="purple", delay=1)
midpoint_ellipse.draw_ellipse(fb, 380, 240, 70, 35, color="orange", delay=1)

# Fill a triangle
barycentric_triangle.fill_triangle(
    fb,
    (300, 300),
    (450, 320),
    (380, 370),
    color="pink",
    delay=0
)

# Fill a polygon
polygon = [(40, 300), (100, 260), (170, 310), (140, 360), (60, 350)]
scanline_fill.fill_polygon(fb, polygon, color="gray", delay=0)

root.mainloop()
```

Run the demo:

```bash
python demo.py
```

## Algorithm Overview

### FrameBuffer

`FrameBuffer` wraps a `tkinter.Canvas` and stores pixel colors in a 2D list. It provides methods to check bounds, set a pixel, read a pixel, and clear the canvas.

### Line Drawing

The project includes two line drawing methods:

- **DDA Algorithm**: Uses incremental floating-point steps and rounds each calculated point.
- **Bresenham Line Algorithm**: Uses an integer decision variable to efficiently choose the next pixel.

### Circle Drawing

The project includes:

- **Bresenham Circle Algorithm**
- **Midpoint Circle Algorithm**

Both use circle symmetry to plot points in all eight octants.

### Ellipse Drawing

The project includes:

- **Bresenham Ellipse Algorithm**
- **Midpoint Ellipse Algorithm**

Both algorithms plot four symmetric points around the ellipse center.

### Filling Algorithms

The project includes four filling approaches:

- **Barycentric Triangle Fill**: Fills a triangle by testing pixels inside the triangle using edge functions.
- **Scanline Polygon Fill**: Finds polygon intersections on each scanline and fills between pairs of intersections.
- **Flood Fill**: Replaces a connected region of the same color with a new color.
- **Boundary Fill**: Fills an area until a boundary color is reached.

## API Reference

### `FrameBuffer`

```python
fb = FrameBuffer(canvas, width, height)
fb.set_pixel(x, y, color)
fb.get_pixel(x, y)
fb.in_bounds(x, y)
fb.clear()
```

### Line Algorithms

```python
dda.draw_line(fb, x0, y0, x1, y1, color="black", delay=5)
bresenham_line.draw_line(fb, x0, y0, x1, y1, color="black", delay=2)
```

### Circle Algorithms

```python
bresenham_circle.draw_circle(fb, xc, yc, r, color="black", delay=2)
midpoint_circle.draw_circle(fb, xc, yc, r, color="black", delay=2)
```

### Ellipse Algorithms

```python
bresenham_ellipse.draw_ellipse(fb, xc, yc, rx, ry, color="black", delay=2)
midpoint_ellipse.draw_ellipse(fb, xc, yc, rx, ry, color="black", delay=2)
```

### Fill Algorithms

```python
barycentric_triangle.fill_triangle(fb, v0, v1, v2, color="purple", delay=0)
scanline_fill.fill_polygon(fb, vertices, color="gray", delay=0)
flood_fill.flood_fill(fb, x, y, new_color="blue", connectivity=4, delay=0)
boundary_fill.boundary_fill(fb, x, y, fill_color="green", boundary_color="black", connectivity=4, delay=0)
```

## Notes

- Coordinates are integer pixel positions.
- Color values can be any color string accepted by `tkinter`, such as `"black"`, `"red"`, `"#00ff00"`, or `"purple"`.
- The `delay` parameter is measured in milliseconds and can be used to slow down the drawing process for animation.
- Fill algorithms support `connectivity=4` or `connectivity=8` where applicable.
- Several modules use the same function names, such as `draw_line`, `draw_circle`, and `draw_ellipse`. Import modules by name instead of using wildcard imports.

## Suggested `.gitignore`

```gitignore
__pycache__/
*.pyc
```

## Educational Purpose

This project is designed for students and beginners studying computer graphics. It focuses on readability and visual demonstration rather than production-level rendering performance.

## License

Add your preferred license here, for example MIT License.
