
import time
def edge(p1, p2, x, y):
    (x1,y1), (x2,y2) = p1, p2
    return (x - x1)*(y2 - y1) - (y - y1)*(x2 - x1)

def fill_triangle(fb, v0, v1, v2, color='purple', delay=0):
    xs, ys = [v0[0],v1[0],v2[0]], [v0[1],v1[1],v2[1]]
    min_x, max_x = max(0,min(xs)), min(fb.width-1,max(xs))
    min_y, max_y = max(0,min(ys)), min(fb.height-1,max(ys))
    area = edge(v0, v1, v2[0], v2[1])
    if area == 0: return
    for y in range(min_y, max_y+1):
        for x in range(min_x, max_x+1):
            w0 = edge(v1, v2, x, y)
            w1 = edge(v2, v0, x, y)
            w2 = edge(v0, v1, x, y)
            if (w0 >= 0 and w1 >= 0 and w2 >= 0) or (w0 <= 0 and w1 <= 0 and w2 <= 0):
                fb.set_pixel(x, y, color)
        fb.canvas.update(); 
        if delay: time.sleep(delay/1000.0)
