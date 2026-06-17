
import time
def _plot4(fb, xc, yc, x, y, color):
    fb.set_pixel(xc + x, yc + y, color)
    fb.set_pixel(xc - x, yc + y, color)
    fb.set_pixel(xc + x, yc - y, color)
    fb.set_pixel(xc - x, yc - y, color)

def draw_ellipse(fb, xc, yc, rx, ry, color='black', delay=2):
    x, y = 0, ry
    rx2, ry2 = rx*rx, ry*ry
    dx, dy = 0, 2*rx2*y
    d1 = ry2 - rx2*ry + rx2//4
    while dx < dy:
        _plot4(fb, xc, yc, x, y, color); fb.canvas.update(); time.sleep(delay/1000.0)
        if d1 < 0: x += 1; dx += 2*ry2; d1 += dx + ry2
        else: x += 1; y -= 1; dx += 2*ry2; dy -= 2*rx2; d1 += dx - dy + ry2
    d2 = ry2*(x + 0.5)*(x + 0.5) + rx2*(y - 1)*(y - 1) - rx2*ry2
    while y >= 0:
        _plot4(fb, xc, yc, x, y, color); fb.canvas.update(); time.sleep(delay/1000.0)
        if d2 > 0: y -= 1; dy -= 2*rx2; d2 += rx2 - dy
        else: y -= 1; x += 1; dx += 2*ry2; dy -= 2*rx2; d2 += dx - dy + rx2
