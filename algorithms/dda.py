
import time
def draw_line(fb, x0, y0, x1, y1, color='black', delay=5):
    dx = x1 - x0
    dy = y1 - y0
    steps = max(abs(dx), abs(dy))
    if steps == 0:
        fb.set_pixel(x0, y0, color); return
    x_inc = dx / steps; y_inc = dy / steps
    x, y = x0, y0
    for _ in range(int(steps)+1):
        fb.set_pixel(round(x), round(y), color)
        fb.canvas.update(); time.sleep(delay/1000.0)
        x += x_inc; y += y_inc
