import tkinter as tk
import math
import random

WIDTH, HEIGHT = 700, 700
DELAY = 16  # ms per frame (~60 FPS)

# Siklus animasi (dalam frame): mekar -> bertahan -> menutup -> istirahat
BLOOM_END = 220
HOLD_END = 460
CLOSE_END = 580
CYCLE = 640


def smooth(x):
    """Easing halus 0..1."""
    x = max(0.0, min(1.0, x))
    return x * x * (3 - 2 * x)


def lerp(a, b, t):
    return a + (b - a) * t


def rot(px, py, ang):
    c, s = math.cos(ang), math.sin(ang)
    return px * c - py * s, px * s + py * c


def hexcol(r, g, b):
    return f"#{int(max(0, min(255, r))):02x}{int(max(0, min(255, g))):02x}{int(max(0, min(255, b))):02x}"


class LilyApp:
    def __init__(self, root):
        self.root = root
        root.title("Bunga Lily")
        self.canvas = tk.Canvas(root, width=WIDTH, height=HEIGHT, bg="#0b1530", highlightthickness=0)
        self.canvas.pack()
        self.t = 0
        self.stars = [(random.randint(0, WIDTH), random.randint(0, 380), random.random() * 6.28)
                      for _ in range(60)]
        self.pollen = [[random.randint(200, 500), random.randint(150, 450), random.random() * 6.28]
                       for _ in range(18)]
        self.canvas.bind("<Button-1>", self.restart)  # klik = mekar dari awal lagi
        self.animate()

    def restart(self, _event=None):
        self.t = 0

    # ---------- bagian-bagian bunga ----------
    def bloom_amount(self):
        f = self.t % CYCLE
        if f < BLOOM_END:
            return smooth(f / BLOOM_END)
        if f < HOLD_END:
            return 1.0
        if f < CLOSE_END:
            return 1.0 - smooth((f - HOLD_END) / (CLOSE_END - HOLD_END))
        return 0.0

    def draw_background(self):
        c = self.canvas
        for x, y, ph in self.stars:
            tw = 0.5 + 0.5 * math.sin(self.t * 0.04 + ph)
            v = int(90 + 150 * tw)
            r = 1 + tw
            c.create_oval(x - r, y - r, x + r, y + r, fill=hexcol(v, v, v + 15), outline="")
        # tanah / rumput sederhana
        c.create_rectangle(0, HEIGHT - 40, WIDTH, HEIGHT, fill="#0f2a1a", outline="")

    def stem_point(self, s, sway):
        """Titik pada batang (s: 0 = bawah, 1 = atas)."""
        stem_len = 400
        x = WIDTH / 2 + sway * s * s
        y = HEIGHT - 40 - s * stem_len
        return x, y

    def draw_stem_and_leaves(self, sway):
        c = self.canvas
        pts = []
        for i in range(21):
            x, y = self.stem_point(i / 20, sway)
            pts += [x, y]
        c.create_line(*pts, fill="#2e8b4f", width=8, smooth=True, capstyle="round")
        c.create_line(*pts, fill="#49b36b", width=3, smooth=True, capstyle="round")

        # daun lonjong yang ikut bergoyang
        leaves = [(0.18, -1, 150), (0.32, 1, 140), (0.47, -1, 120), (0.60, 1, 100)]
        for s, side, length in leaves:
            bx, by = self.stem_point(s, sway)
            flutter = math.sin(self.t * 0.04 + s * 8) * 0.07
            base_ang = side * (math.pi / 2 - 0.9) - math.pi / 2 * 0 + flutter
            # arah daun: ke samping dan sedikit ke atas
            ang = (-0.55 if side > 0 else math.pi + 0.55) - side * flutter
            w = length * 0.14
            local = [(0, 0), (length * 0.25, -w), (length * 0.6, -w * 0.9),
                     (length, 0), (length * 0.6, w * 0.9), (length * 0.25, w)]
            poly = []
            for px, py in local:
                rx, ry = rot(px, py, ang)
                poly += [bx + rx, by + ry]
            c.create_polygon(*poly, fill="#2f9a56", outline="#1f6e3c", smooth=True)
            tx, ty = rot(length * 0.9, 0, ang)
            c.create_line(bx, by, bx + tx, by + ty, fill="#7fd39a", width=1)

    def draw_petal(self, cx, cy, angle, length, width, tilt, shade):
        """Satu kelopak runcing, dengan garis tengah dan semburat warna."""
        c = self.canvas
        local = [(0, 0), (length * 0.22, -width * 0.55), (length * 0.55, -width),
                 (length * 0.85, -width * 0.6), (length, 0),
                 (length * 0.85, width * 0.6), (length * 0.55, width),
                 (length * 0.22, width * 0.55)]

        def place(points):
            out = []
            for px, py in points:
                rx, ry = rot(px, py, angle)
                rx, ry = rot(rx, ry, tilt)
                out += [cx + rx, cy + ry]
            return out

        base = (255, 236 - 10 * shade, 242 - 8 * shade)
        c.create_polygon(*place(local), fill=hexcol(*base), outline=hexcol(240, 170, 200), smooth=True)

        # lapisan dalam: semburat pink lembut
        inner = [(x * 0.82, y * 0.55) for x, y in local]
        c.create_polygon(*place(inner), fill=hexcol(255, 196, 218), outline="", smooth=True)

        # garis tengah hijau-kuning khas lily
        mid = place([(length * 0.05, 0), (length * 0.55, 0)])
        c.create_line(*mid, fill="#d9e88a", width=2)

        # bintik-bintik
        for k in range(5):
            dx = length * (0.3 + 0.08 * k)
            dy = ((k % 2) * 2 - 1) * width * 0.25
            px, py = place([(dx, dy)])[:2]
            c.create_oval(px - 1.5, py - 1.5, px + 1.5, py + 1.5, fill="#c2487e", outline="")

    def draw_flower(self, fx, fy, tilt, bloom):
        c = self.canvas
        length = 135
        # 6 kelopak: sudut terbuka vs sudut menguncup (0 rad = ke kanan, -90° = ke atas)
        open_offsets = [-100, -60, -20, 20, 60, 100]
        closed_offsets = [-9, -5, -2, 2, 5, 9]
        order = sorted(range(6), key=lambda i: -abs(open_offsets[i]))  # kelopak samping digambar dulu

        sway_flutter = math.sin(self.t * 0.05) * 3 * bloom
        for i in order:
            off = lerp(closed_offsets[i], open_offsets[i], bloom) + sway_flutter * (1 if i % 2 else -1)
            angle = math.radians(-90 + off)
            width = lerp(18, 34, bloom) * (1.1 if i % 2 == 0 else 0.95)
            plen = length * lerp(0.85, 1.0, bloom)
            self.draw_petal(fx, fy, angle, plen, width, tilt, shade=i % 2)

        # benang sari + kepala sari
        if bloom > 0.35:
            a = smooth((bloom - 0.35) / 0.65)
            for k in range(6):
                ang = math.radians(-90 + lerp(-38, 38, k / 5))
                l = 70 * a
                ex, ey = rot(l * math.cos(ang), l * math.sin(ang), tilt)
                c.create_line(fx, fy, fx + ex, fy + ey, fill="#e9e3a0", width=2)
                c.create_oval(fx + ex - 4, fy + ey - 3, fx + ex + 4, fy + ey + 3,
                              fill="#8a4b1a", outline="")
            # putik (lebih panjang)
            ex, ey = rot(0, -85 * a, tilt)
            c.create_line(fx, fy, fx + ex, fy + ey, fill="#cfe18a", width=3)
            c.create_oval(fx + ex - 4, fy + ey - 4, fx + ex + 4, fy + ey + 4, fill="#f0c040", outline="")

    def draw_pollen(self, bloom):
        if bloom < 0.8:
            return
        for p in self.pollen:
            p[0] += math.sin(self.t * 0.03 + p[2]) * 0.4
            p[1] -= 0.3
            if p[1] < 80:
                p[0] = random.randint(250, 450)
                p[1] = random.randint(250, 400)
            self.canvas.create_oval(p[0] - 1.5, p[1] - 1.5, p[0] + 1.5, p[1] + 1.5,
                                    fill="#ffe9a0", outline="")

    # ---------- loop animasi ----------
    def animate(self):
        self.canvas.delete("all")
        self.draw_background()

        sway = math.sin(self.t * 0.025) * 38 + math.sin(self.t * 0.011) * 14
        bloom = self.bloom_amount()

        self.draw_stem_and_leaves(sway)

        fx, fy = self.stem_point(1.0, sway)
        # kemiringan ujung batang mengikuti arah lengkungannya
        tilt = math.atan2(2 * sway, 400) * 1.0
        self.draw_flower(fx, fy, tilt, bloom)
        self.draw_pollen(bloom)

        self.t += 1
        self.root.after(DELAY, self.animate)


if __name__ == "__main__":
    root = tk.Tk()
    LilyApp(root)
    root.mainloop()