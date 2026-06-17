
import time
def _plot4(fb, xc, yc, x, y, color):
    fb.set_pixel(xc + x, yc + y, color)
    fb.set_pixel(xc - x, yc + y, color)
    fb.set_pixel(xc + x, yc - y, color)
    fb.set_pixel(xc - x, yc - y, color)

def draw_ellipse(fb, xc, yc, rx, ry, color='black', delay=2):
    x, y = 0, ry
    rx2, ry2 = rx*rx, ry*ry
    two_rx2, two_ry2 = 2*rx2, 2*ry2
    p1 = ry2 - rx2*ry + 0.25*rx2
    dx, dy = two_ry2*x, two_rx2*y
    while dx < dy:
        _plot4(fb, xc, yc, x, y, color); fb.canvas.update(); time.sleep(delay/1000.0)
        x += 1; dx += two_ry2
        if p1 < 0: p1 += dx + ry2
        else: y -= 1; dy -= two_rx2; p1 += dx - dy + ry2
    p2 = ry2*(x+0.5)*(x+0.5) + rx2*(y-1)*(y-1) - rx2*ry2
    while y >= 0:
        _plot4(fb, xc, yc, x, y, color); fb.canvas.update(); time.sleep(delay/1000.0)
        y -= 1; dy -= two_rx2
        if p2 > 0: p2 += rx2 - dy
        else: x += 1; dx += two_ry2; p2 += dx - dy + rx2
