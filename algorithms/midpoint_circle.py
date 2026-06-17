
import time
def _plot_octants(fb, xc, yc, x, y, color):
    for px, py in [(xc+x,yc+y),(xc-x,yc+y),(xc+x,yc-y),(xc-x,yc-y),
                   (xc+y,yc+x),(xc-y,yc+x),(xc+y,yc-x),(xc-y,yc-x)]:
        fb.set_pixel(px, py, color)

def draw_circle(fb, xc, yc, r, color='black', delay=2):
    x, y, d = 0, r, 1 - r
    while x <= y:
        _plot_octants(fb, xc, yc, x, y, color)
        fb.canvas.update(); time.sleep(delay/1000.0)
        x += 1
        if d < 0: d += 2*x + 1
        else: y -= 1; d += 2*(x - y) + 1
