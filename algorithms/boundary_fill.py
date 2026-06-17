
import time
def boundary_fill(fb, x, y, fill_color='green', boundary_color='black', connectivity=4, delay=0):
    stack = [(x,y)]
    while stack:
        cx, cy = stack.pop()
        if not fb.in_bounds(cx, cy): continue
        col = fb.get_pixel(cx, cy)
        if col == boundary_color or col == fill_color: continue
        fb.set_pixel(cx, cy, fill_color); fb.canvas.update(); 
        if delay: time.sleep(delay/1000.0)
        nbrs = [(cx+1,cy),(cx-1,cy),(cx,cy+1),(cx,cy-1)]
        if connectivity == 8:
            nbrs += [(cx+1,cy+1),(cx-1,cy+1),(cx+1,cy-1),(cx-1,cy-1)]
        for nx, ny in nbrs:
            if fb.in_bounds(nx, ny):
                ncol = fb.get_pixel(nx, ny)
                if ncol != boundary_color and ncol != fill_color:
                    stack.append((nx, ny))
