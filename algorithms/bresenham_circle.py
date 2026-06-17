
import time
def _plot(fb, xc, yc, x, y, color):
    for px, py in [(xc+x,yc+y),(xc-x,yc+y),(xc+x,yc-y),(xc-x,yc-y),
                   (xc+y,yc+x),(xc-y,yc+x),(xc+y,yc-x),(xc-y,yc-x)]:
        fb.set_pixel(px, py, color)

def draw_circle(fb, xc, yc, r, color='black', delay=2):
    x, y, d = 0, r, 3 - 2*r
    while x <= y:
        _plot(fb, xc, yc, x, y, color)
        fb.canvas.update(); time.sleep(delay/1000.0)
        if d < 0: d = d + 4*x + 6
        else: d = d + 4*(x - y) + 10; y -= 1
        x += 1
