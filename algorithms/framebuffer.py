
class FrameBuffer:
    def __init__(self, canvas, width, height):
        self.canvas = canvas
        self.width = width
        self.height = height
        self.buf = [[None for _ in range(width)] for _ in range(height)]

    def in_bounds(self, x, y):
        return 0 <= x < self.width and 0 <= y < self.height

    def set_pixel(self, x, y, color="black"):
        if not self.in_bounds(x, y):
            return
        self.canvas.create_rectangle(x, y, x+1, y+1, outline=color, fill=color)
        self.buf[y][x] = color

    def get_pixel(self, x, y):
        if not self.in_bounds(x, y):
            return None
        return self.buf[y][x]

    def clear(self):
        self.canvas.delete("all")
        for y in range(self.height):
            for x in range(self.width):
                self.buf[y][x] = None
