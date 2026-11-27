import turtle
import random

layar = turtle.Screen()
layar.setup(800, 600)
layar.bgcolor("#29235c")
layar.title("Selamat Ulang Tahun!")

pena = turtle.Turtle()
pena.hideturtle()
pena.speed(0)

warna = ["#ff85aa", "#81d5e9", "#ffd570",
         "#a4e5ae", "#c6a5ff"]
balon = []
for i in range(12):
    balon.append({
        "x": random.randint(-370, 370),
        "y": random.randint(-320, 290),
        "warna": random.choice(warna),
        "laju": random.uniform(1, 3)
    })

candaan = [
    "Umur cuma angka. Angka yang makin susah disembunyikan!",
    "Tenang, keriput itu cuma garis senyum yang lembur.",
    "Selamat! Level baru terbuka, stamina belum tentu.",
    "Kue dulu, mikirin umur belakangan!"
]
detik = 0

def tulis(x, y, teks, ukuran, warna_teks):
    pena.penup()
    pena.goto(x, y)
    pena.color(warna_teks)
    pena.write(teks, align="center",
               font=("Arial", ukuran, "bold"))

def gambar_balon(x, y, warna_balon):
    pena.penup()
    pena.goto(x, y)
    pena.color(warna_balon)
    pena.begin_fill()
    pena.circle(18)
    pena.end_fill()
    pena.goto(x, y)
    pena.color("#f2dfff")
    pena.pendown()
    pena.goto(x + 5, y - 55)
    pena.penup()

def animasi():
    global detik
    pena.clear()
    tulis(0, 165, "SELAMAT ULANG TAHUN!",
          31, "#ffffff")
    tulis(0, 68, "  🎂  ", 42, "#ffda78")
    tulis(0, -20, candaan[(detik // 90) % len(candaan)],
          14, "#ffe4f0")
    tulis(0, -70, "Semoga harimu seceria balon ini!",
          17, "#aee9f3")

    for b in balon:
        gambar_balon(b["x"], b["y"], b["warna"])
        b["y"] += b["laju"]
        if b["y"] > 310:
            b["y"] = -320
            b["x"] = random.randint(-370, 370)

    layar.update()
    detik += 1
    layar.ontimer(animasi, 30)

layar.tracer(0)
animasi()
layar.mainloop()