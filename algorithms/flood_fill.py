
import time
def flood_fill(fb, x, y, new_color='blue', connectivity=4, delay=0):
    target = fb.get_pixel(x, y)
    if target == new_color: return
    stack = [(x,y)]
    while stack:
        cx, cy = stack.pop()
        if not fb.in_bounds(cx, cy): continue
        if fb.get_pixel(cx, cy) != target: continue
        fb.set_pixel(cx, cy, new_color); fb.canvas.update(); 
        if delay: time.sleep(delay/1000.0)
        nbrs = [(cx+1,cy),(cx-1,cy),(cx,cy+1),(cx,cy-1)]
        if connectivity == 8:
            nbrs += [(cx+1,cy+1),(cx-1,cy+1),(cx+1,cy-1),(cx-1,cy-1)]
        for nx, ny in nbrs:
            if fb.in_bounds(nx, ny) and fb.get_pixel(nx, ny) == target:
                stack.append((nx, ny))
