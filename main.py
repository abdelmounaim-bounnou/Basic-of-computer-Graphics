import tkinter as tk
from tkinter import ttk, messagebox
import re

from algorithms.framebuffer import FrameBuffer
from algorithms import (
    dda,
    bresenham_line,
    midpoint_circle,
    bresenham_circle,
    midpoint_ellipse,
    bresenham_ellipse,
    scanline_fill,
    flood_fill,
    boundary_fill,
    barycentric_triangle,
)

# ===================== TEXT CLEANING ======================
def clean_explanation(text: str) -> str:
    text = re.sub(r"[#*`_>-]", "", text)
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip()

# ===================== SAFE EXPLANATION (NO AI REQUIRED) ======================
def fallback_explanation(title, details):
    return (
        f"{title}\n\n"
        f"This algorithm was executed within a raster graphics environment. {details} "
        "The procedure begins by interpreting the geometric definition of the primitive "
        "and mapping it onto a discrete pixel grid. At each iteration, a decision criterion "
        "is evaluated to determine which pixel best approximates the ideal mathematical form. "
        "This process continues incrementally, ensuring continuity and visual accuracy while "
        "minimizing computational overhead. The final rasterized output represents an efficient "
        "approximation of the intended shape using integer-based calculations suitable for "
        "real-time rendering systems."
    )

# ===================== LLM SETUP (OPTIONAL) ======================
OPENAI_API_KEY = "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"   # ← leave empty to disable safely
LLM_MODEL = "gpt-4o-mini"

_openai_mode = None
_client = None

def _init_openai():
    global _openai_mode, _client
    try:
        import openai
        if hasattr(openai, "OpenAI"):
            _openai_mode = "v1"
            _client = openai.OpenAI(api_key=OPENAI_API_KEY)
        else:
            openai.api_key = OPENAI_API_KEY
            _openai_mode = "legacy"
            _client = openai
    except Exception:
        _client = None

def llm_explain(title: str, details: str) -> str:
    if not OPENAI_API_KEY:
        return fallback_explanation(title, details)

    global _client
    if _client is None:
        _init_openai()
    if _client is None:
        return fallback_explanation(title, details)

    prompt = (
        "You are a university computer graphics lecturer writing a laboratory report. "
        "Write a very detailed step by step explanation using full sentences only. "
        "Use plain academic language. Do not use symbols, markdown, bullet points, or headings. "
        f"Algorithm: {title}. Context: {details}."
    )

    try:
        if _openai_mode == "v1":
            r = _client.chat.completions.create(
                model=LLM_MODEL,
                messages=[
                    {"role": "system", "content": "You are a computer graphics lecturer."},
                    {"role": "user", "content": prompt},
                ],
            )
            return clean_explanation(r.choices[0].message.content)
        else:
            r = _client.ChatCompletion.create(
                model=LLM_MODEL,
                messages=[
                    {"role": "system", "content": "You are a computer graphics lecturer."},
                    {"role": "user", "content": prompt},
                ],
            )
            return clean_explanation(r["choices"][0]["message"]["content"])
    except Exception:
        return fallback_explanation(title, details)

# ===================== GUI SETUP ======================
WIDTH, HEIGHT = 600, 600

root = tk.Tk()
root.title("Rasterization Learning Tool")
root.geometry("1200x1000")
root.configure(bg="#eceff1")

main = ttk.Frame(root)
main.pack(fill="both", expand=True, padx=10, pady=10)

controls = ttk.Frame(main, width=320)
controls.pack(side="left", fill="y", padx=(0, 10))

viewer = ttk.Frame(main)
viewer.pack(side="right", fill="both", expand=True)

# ===================== ALGORITHMS ======================
algos = [
    "DDA Line", "Bresenham Line",
    "Midpoint Circle", "Bresenham Circle",
    "Midpoint Ellipse", "Bresenham Ellipse",
    "Scanline Polygon Fill",
    "Flood Fill (4)", "Flood Fill (8)",
    "Boundary Fill (4)", "Boundary Fill (8)",
    "Barycentric Triangle",
]

algo_var = tk.StringVar(value=algos[0])

ttk.Label(controls, text="Algorithm", font=("Segoe UI", 11, "bold")).pack(anchor="w")
algo_combo = ttk.Combobox(controls, values=algos, textvariable=algo_var, state="readonly")
algo_combo.pack(fill="x", pady=5)

param_frame = ttk.LabelFrame(controls, text="Parameters")
param_frame.pack(fill="x", pady=10)

entries = {}

def add_param(label):
    row = ttk.Frame(param_frame)
    row.pack(fill="x", pady=2)
    ttk.Label(row, text=label, width=22).pack(side="left")
    e = ttk.Entry(row)
    e.pack(side="right", fill="x", expand=True)
    entries[label] = e

def build_params(*_):
    for w in param_frame.winfo_children():
        w.destroy()
    entries.clear()

    a = algo_var.get()

    if a in ("DDA Line", "Bresenham Line"):
        for p in ["x0", "y0", "x1", "y1"]:
            add_param(p)
    elif "Circle" in a:
        for p in ["xc", "yc", "r"]:
            add_param(p)
    elif "Ellipse" in a:
        for p in ["xc", "yc", "rx", "ry"]:
            add_param(p)
    elif a == "Scanline Polygon Fill":
        add_param("vertices (x,y;x,y;...)")
        add_param("color")
    elif "Flood Fill" in a:
        add_param("seed_x")
        add_param("seed_y")
        add_param("fill_color")
    elif "Boundary Fill" in a:
        add_param("seed_x")
        add_param("seed_y")
        add_param("fill_color")
        add_param("boundary_color")
    elif a == "Barycentric Triangle":
        add_param("v0 (x,y)")
        add_param("v1 (x,y)")
        add_param("v2 (x,y)")

build_params()
algo_combo.bind("<<ComboboxSelected>>", build_params)

# ===================== CANVAS ======================
canvas = tk.Canvas(viewer, width=WIDTH, height=HEIGHT, bg="white")
canvas.pack(pady=10)
fb = FrameBuffer(canvas, WIDTH, HEIGHT)

# ===================== EXPLANATION ======================
explain = tk.Text(
    viewer,
    height=30,
    wrap="word",
    font=("Times New Roman", 12),
    bg="#fafafa"
)
explain.pack(fill="both", expand=True, padx=10, pady=10)

explain.tag_config("title", foreground="#0D47A1", font=("Times New Roman", 15, "bold"))
explain.tag_config("body", foreground="#263238", font=("Times New Roman", 12))

def show_explanation(text, title):
    explain.delete("1.0", "end")
    explain.insert("end", title + "\n\n", "title")
    explain.insert("end", text, "body")

# ===================== DRAW ======================
def parse_xy(t):
    x, y = t.split(",")
    return int(x), int(y)

def on_draw():
    fb.clear()
    a = algo_var.get()

    try:
        if a == "DDA Line":
            x0,y0,x1,y1 = map(int, (entries["x0"].get(),entries["y0"].get(),entries["x1"].get(),entries["y1"].get()))
            dda.draw_line(fb, x0, y0, x1, y1)
            detail = f"A line was drawn from ({x0},{y0}) to ({x1},{y1})."

        elif a == "Bresenham Line":
            x0,y0,x1,y1 = map(int, (entries["x0"].get(),entries["y0"].get(),entries["x1"].get(),entries["y1"].get()))
            bresenham_line.draw_line(fb, x0, y0, x1, y1)
            detail = f"A line was drawn from ({x0},{y0}) to ({x1},{y1})."

        elif a == "Midpoint Circle":
            xc,yc,r = int(entries["xc"].get()),int(entries["yc"].get()),int(entries["r"].get())
            midpoint_circle.draw_circle(fb, xc, yc, r)
            detail = f"A circle centered at ({xc},{yc}) with radius {r}."

        elif a == "Bresenham Circle":
            xc,yc,r = int(entries["xc"].get()),int(entries["yc"].get()),int(entries["r"].get())
            bresenham_circle.draw_circle(fb, xc, yc, r)
            detail = f"A circle centered at ({xc},{yc}) with radius {r}."

        elif a == "Midpoint Ellipse":
            xc,yc,rx,ry = int(entries["xc"].get()),int(entries["yc"].get()),int(entries["rx"].get()),int(entries["ry"].get())
            midpoint_ellipse.draw_ellipse(fb, xc, yc, rx, ry)
            detail = f"An ellipse centered at ({xc},{yc})."

        elif a == "Bresenham Ellipse":
            xc,yc,rx,ry = int(entries["xc"].get()),int(entries["yc"].get()),int(entries["rx"].get()),int(entries["ry"].get())
            bresenham_ellipse.draw_ellipse(fb, xc, yc, rx, ry)
            detail = f"An ellipse centered at ({xc},{yc})."

        elif a == "Scanline Polygon Fill":
            verts = [tuple(map(int,v.split(","))) for v in entries["vertices (x,y;x,y;...)"].get().split(";")]
            scanline_fill.fill_polygon(fb, verts)
            detail = "A polygon was filled using scanline conversion."

        elif a == "Flood Fill (4)":
            flood_fill.fill(fb, int(entries["seed_x"].get()), int(entries["seed_y"].get()), entries["fill_color"].get(), 4)
            detail = "A flood fill using 4-connected neighborhood."

        elif a == "Flood Fill (8)":
            flood_fill.fill(fb, int(entries["seed_x"].get()), int(entries["seed_y"].get()), entries["fill_color"].get(), 8)
            detail = "A flood fill using 8-connected neighborhood."

        elif a == "Boundary Fill (4)":
            boundary_fill.fill(fb, int(entries["seed_x"].get()), int(entries["seed_y"].get()),
                               entries["fill_color"].get(), entries["boundary_color"].get(), 4)
            detail = "A boundary fill using 4-connected neighborhood."

        elif a == "Boundary Fill (8)":
            boundary_fill.fill(fb, int(entries["seed_x"].get()), int(entries["seed_y"].get()),
                               entries["fill_color"].get(), entries["boundary_color"].get(), 8)
            detail = "A boundary fill using 8-connected neighborhood."

        elif a == "Barycentric Triangle":
            v0,v1,v2 = parse_xy(entries["v0 (x,y)"].get()),parse_xy(entries["v1 (x,y)"].get()),parse_xy(entries["v2 (x,y)"].get())
            barycentric_triangle.fill_triangle(fb, v0, v1, v2)
            detail = f"A triangle defined by {v0}, {v1}, and {v2}."

        explanation = llm_explain(a, detail)
        show_explanation(explanation, a + " Explanation")

    except Exception as e:
        messagebox.showerror("Error", str(e))

# ===================== BUTTONS ======================
ttk.Button(controls, text="Draw", command=on_draw).pack(fill="x", pady=5)
ttk.Button(controls, text="Clear", command=lambda:(fb.clear(), explain.delete("1.0","end"))).pack(fill="x")

root.mainloop()
