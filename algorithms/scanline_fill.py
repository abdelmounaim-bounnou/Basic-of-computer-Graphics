
import time, math
def fill_polygon(fb, vertices, color='gray', delay=0):
    if len(vertices) < 3: return
    ys = [y for _, y in vertices]
    y_min, y_max = max(0, min(ys)), min(fb.height-1, max(ys))
    for y in range(y_min, y_max+1):
        xs = []
        for i in range(len(vertices)):
            x1, y1 = vertices[i]; x2, y2 = vertices[(i+1)%len(vertices)]
            if y1 == y2: continue
            if (y >= min(y1,y2)) and (y < max(y1,y2)):
                x = x1 + (y - y1) * (x2 - x1) / (y2 - y1)
                xs.append(x)
        xs.sort()
        for i in range(0, len(xs), 2):
            if i+1 >= len(xs): break
            x_start, x_end = math.ceil(xs[i]), math.floor(xs[i+1])
            for x in range(x_start, x_end+1):
                fb.set_pixel(x, y, color)
        fb.canvas.update(); 
        if delay: time.sleep(delay/1000.0)
