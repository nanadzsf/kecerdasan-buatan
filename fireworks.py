import tkinter as tk
import random
import math

WIDTH, HEIGHT = 900, 600
GRAVITY = 0.06
FPS_DELAY = 16  # ms per frame (~60 FPS)

COLORS = [
    (255, 80, 80), (255, 180, 50), (255, 255, 100),
    (100, 255, 150), (80, 200, 255), (200, 120, 255), (255, 120, 220),
]


def to_hex(rgb, brightness=1.0):
    r, g, b = (max(0, min(255, int(c * brightness))) for c in rgb)
    return f"#{r:02x}{g:02x}{b:02x}"


class Rocket:
    """Roket yang naik ke atas lalu meledak."""

    def __init__(self):
        self.x = random.randint(100, WIDTH - 100)
        self.y = HEIGHT
        self.vx = random.uniform(-1, 1)
        self.vy = random.uniform(-11, -8)
        self.color = random.choice(COLORS)
        self.exploded = False

    def update(self):
        self.x += self.vx
        self.y += self.vy
        self.vy += GRAVITY
        if self.vy >= -1.5:  # hampir di puncak -> meledak
            self.exploded = True


class Particle:
    """Percikan hasil ledakan."""

    def __init__(self, x, y, color):
        angle = random.uniform(0, 2 * math.pi)
        speed = random.uniform(1, 6)
        self.x, self.y = x, y
        self.vx = math.cos(angle) * speed
        self.vy = math.sin(angle) * speed
        self.color = color
        self.life = random.randint(40, 80)
        self.max_life = self.life

    def update(self):
        self.x += self.vx
        self.y += self.vy
        self.vx *= 0.98
        self.vy = self.vy * 0.98 + GRAVITY
        self.life -= 1


class FireworksApp:
    def __init__(self, root):
        self.root = root
        root.title("Kembang Api")
        self.canvas = tk.Canvas(root, width=WIDTH, height=HEIGHT, bg="black", highlightthickness=0)
        self.canvas.pack()
        self.rockets = []
        self.particles = []
        # klik mouse = luncurkan kembang api ke posisi klik
        self.canvas.bind("<Button-1>", self.on_click)
        self.animate()

    def on_click(self, event):
        self.explode(event.x, event.y, random.choice(COLORS))

    def explode(self, x, y, color):
        for _ in range(random.randint(80, 140)):
            # sebagian partikel pakai warna lain agar lebih meriah
            c = color if random.random() < 0.8 else random.choice(COLORS)
            self.particles.append(Particle(x, y, c))

    def animate(self):
        # peluncuran acak
        if random.random() < 0.04:
            self.rockets.append(Rocket())

        self.canvas.delete("all")

        for rocket in self.rockets[:]:
            rocket.update()
            if rocket.exploded:
                self.explode(rocket.x, rocket.y, rocket.color)
                self.rockets.remove(rocket)
            else:
                self.canvas.create_oval(
                    rocket.x - 2, rocket.y - 2, rocket.x + 2, rocket.y + 2,
                    fill="white", outline=""
                )

        for p in self.particles[:]:
            p.update()
            if p.life <= 0:
                self.particles.remove(p)
                continue
            fade = p.life / p.max_life
            size = 1 + 2 * fade
            self.canvas.create_oval(
                p.x - size, p.y - size, p.x + size, p.y + size,
                fill=to_hex(p.color, fade), outline=""
            )

        self.root.after(FPS_DELAY, self.animate)


if __name__ == "__main__":
    root = tk.Tk()
    FireworksApp(root)
    root.mainloop()