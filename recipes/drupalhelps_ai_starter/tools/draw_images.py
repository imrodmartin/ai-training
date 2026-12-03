"""Draws the 10 non-photo sample images for the starter recipe.

Run: python3 tools/draw_images.py   (needs pillow and matplotlib)
Writes PNGs into ../images. Photos are supplied separately (see README).
"""
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from PIL import Image, ImageDraw, ImageFont

OUT = os.path.join(os.path.dirname(__file__), "..", "images")
os.makedirs(OUT, exist_ok=True)
FD = "/System/Library/Fonts/Supplemental/"
def font(size, bold=False):
    for name in (["Arial Bold.ttf"] if bold else ["Arial.ttf"]):
        try:
            return ImageFont.truetype(FD + name, size)
        except OSError:
            pass
    return ImageFont.load_default(size)

NAVY, TEAL, GOLD, GREY, INK = "#1f3a5f", "#2a7f86", "#d9a441", "#e9edf2", "#1b1b1b"

def save_plt(name):
    plt.savefig(os.path.join(OUT, name), dpi=100)
    plt.close()

# 1. Bar chart: library visits
fig, ax = plt.subplots(figsize=(10, 6))
years, visits = ["2024", "2025", "2026"], [41000, 49500, 58000]
bars = ax.bar(years, visits, color=[TEAL, TEAL, NAVY], width=0.55)
for b, v in zip(bars, visits):
    ax.text(b.get_x() + b.get_width() / 2, v + 900, f"{v:,}", ha="center", fontsize=15, weight="bold", color=INK)
ax.set_title("Riverside Public Library: in-person visits per year", fontsize=17, weight="bold", color=INK, pad=16)
ax.set_ylabel("Visits", fontsize=13)
ax.set_ylim(0, 66000)
ax.yaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda x, _: f"{int(x):,}"))
for s in ("top", "right"):
    ax.spines[s].set_visible(False)
ax.tick_params(labelsize=13)
plt.tight_layout()
save_plt("chart-library-visits.png")

# 2. Donut: 2027 budget
fig, ax = plt.subplots(figsize=(10, 6))
labels = ["Staff", "Books and media", "Buildings", "Technology"]
share = [62, 18, 12, 8]
ax.pie(share, colors=[NAVY, TEAL, GOLD, "#8a99ab"], startangle=90, counterclock=False,
       wedgeprops=dict(width=0.38, edgecolor="white", linewidth=2))
ax.text(0, 0.08, "$4.2M", ha="center", fontsize=24, weight="bold", color=INK)
ax.text(0, -0.16, "2027 budget", ha="center", fontsize=13, color=INK)
ax.legend([f"{l}: {s}%" for l, s in zip(labels, share)], loc="center left", bbox_to_anchor=(1.0, 0.5), fontsize=14, frameon=False)
ax.set_title("Where the 2027 library budget goes", fontsize=17, weight="bold", color=INK)
plt.tight_layout()
save_plt("chart-budget-2027.png")

# 3. Infographic: summer reading
W, H = 1000, 600
im = Image.new("RGB", (W, H), "#fbf6ea")
d = ImageDraw.Draw(im)
d.rectangle([0, 0, W, 110], fill=NAVY)
d.text((W // 2, 55), "Summer Reading 2026 by the numbers", fill="white", font=font(40, True), anchor="mm")
stats = [("2,310", "readers signed up"), ("41,800", "books logged"), ("4", "branches took part"), ("87%", "finished the challenge")]
for i, (num, lab) in enumerate(stats):
    x = 125 + i * 250
    d.ellipse([x - 95, 180, x + 95, 370], fill=[TEAL, GOLD, NAVY, TEAL][i])
    d.text((x, 275), num, fill="white", font=font(46, True), anchor="mm")
    d.text((x, 410), lab, fill=INK, font=font(22), anchor="mm")
d.text((W // 2, 520), "Ages 5 to 12  ·  June 8 to August 14, 2026", fill=INK, font=font(24, True), anchor="mm")
im.save(os.path.join(OUT, "infographic-summer-reading.png"))

# 4. Logo
im = Image.new("RGB", (800, 300), "white")
d = ImageDraw.Draw(im)
d.rounded_rectangle([40, 50, 240, 250], radius=36, fill=NAVY)
for k in range(3):  # river waves
    y = 175 + k * 22
    d.arc([60, y - 20, 140, y + 20], 200, 340, fill=TEAL if k % 2 else "white", width=7)
    d.arc([140, y - 20, 220, y + 20], 200, 340, fill=TEAL if k % 2 else "white", width=7)
d.polygon([(140, 75), (80, 105), (80, 150), (140, 125)], fill=GOLD)   # open book
d.polygon([(140, 75), (200, 105), (200, 150), (140, 125)], fill="#f2c96b")
d.text((280, 115), "Riverside", fill=NAVY, font=font(64, True), anchor="lm")
d.text((282, 185), "PUBLIC LIBRARY", fill=TEAL, font=font(34, True), anchor="lm")
im.save(os.path.join(OUT, "logo-riverside-library.png"))

# 5. Icon: Wi-Fi hotspot lending
im = Image.new("RGB", (512, 512), "white")
d = ImageDraw.Draw(im)
d.ellipse([16, 16, 496, 496], fill=TEAL)
cx, cy = 256, 330
for r in (60, 120, 180):
    d.arc([cx - r, cy - r, cx + r, cy + r], 225, 315, fill="white", width=30)
d.ellipse([cx - 26, cy - 26, cx + 26, cy + 26], fill="white")
im.save(os.path.join(OUT, "icon-wifi-hotspot.png"))

# 6. Decorative border
im = Image.new("RGB", (1200, 120), "#fbf6ea")
d = ImageDraw.Draw(im)
d.line([0, 60, 1200, 60], fill=GOLD, width=3)
for x in range(30, 1200, 60):
    d.ellipse([x - 14, 46, x + 14, 74], fill=TEAL)
    d.polygon([(x, 30), (x + 10, 46), (x - 10, 46)], fill="#7fb37a")
    d.polygon([(x, 90), (x + 10, 74), (x - 10, 74)], fill="#7fb37a")
im.save(os.path.join(OUT, "decorative-leaf-border.png"))

# 7. Map of branches
im = Image.new("RGB", (1000, 650), "#eef1e6")
d = ImageDraw.Draw(im)
river = [(0, 420), (150, 380), (300, 430), (450, 360), (600, 400), (750, 330), (1000, 360)]
d.line(river, fill="#8cc3e8", width=60, joint="curve")
for y in (150, 560):
    d.line([0, y, 1000, y], fill="white", width=14)
for x in (220, 520, 820):
    d.line([x, 0, x, 650], fill="white", width=14)
pins = [("Main Branch", 520, 230), ("Eastside Branch", 820, 230), ("Northgate Branch", 220, 90), ("Harbor Branch", 520, 540)]
for name, x, y in pins:
    d.ellipse([x - 18, y - 18, x + 18, y + 18], fill=NAVY, outline="white", width=4)
    if x > 700:
        d.text((x - 28, y), name, fill=INK, font=font(26, True), anchor="rm")
    else:
        d.text((x + 28, y), name, fill=INK, font=font(26, True), anchor="lm")
d.text((40, 470), "Riverside River", fill="#2c5f84", font=font(22), anchor="lm")
d.rectangle([0, 600, 1000, 650], fill=NAVY)
d.text((500, 625), "Riverside Public Library branches", fill="white", font=font(24, True), anchor="mm")
im.save(os.path.join(OUT, "map-branches.png"))

# Shared browser-window frame for screenshots
def window(title, url):
    im = Image.new("RGB", (1280, 800), "white")
    d = ImageDraw.Draw(im)
    d.rectangle([0, 0, 1280, 44], fill="#dfe3e8")
    for i, c in enumerate(("#ec6a5e", "#f4bf4f", "#61c554")):
        d.ellipse([16 + i * 22, 15, 30 + i * 22, 29], fill=c)
    d.rounded_rectangle([110, 9, 900, 35], radius=8, fill="white")
    d.text((126, 22), url, fill="#555", font=font(16), anchor="lm")
    d.rectangle([0, 44, 1280, 120], fill=NAVY)
    d.text((40, 82), title, fill="white", font=font(30, True), anchor="lm")
    return im, d

# 8. Screenshot: catalog search
im, d = window("Riverside Public Library catalog", "catalog.riverside-library.example/search?q=gardening")
d.rounded_rectangle([40, 150, 900, 200], radius=8, outline="#9aa5b1", width=2)
d.text((60, 175), "gardening", fill=INK, font=font(22), anchor="lm")
d.rounded_rectangle([920, 150, 1080, 200], radius=8, fill=TEAL)
d.text((1000, 175), "Search", fill="white", font=font(22, True), anchor="mm")
d.text((40, 240), "128 results for \"gardening\"", fill=INK, font=font(22, True), anchor="lm")
rows = [("The Year-Round Vegetable Garden", "Book · Available at Main Branch", True),
        ("Small Space Gardening", "E-book · 2 of 3 copies available", True),
        ("Native Plants of the River Valley", "Book · All copies checked out · 4 holds", False),
        ("Composting for Beginners", "Audiobook · Available now", True)]
for i, (t, sub, ok) in enumerate(rows):
    y = 290 + i * 120
    d.rectangle([40, y, 1240, y + 100], outline="#d5dbe1", width=2)
    d.rectangle([60, y + 15, 120, y + 85], fill=[TEAL, GOLD, NAVY, "#8a99ab"][i])
    d.text((145, y + 35), t, fill=NAVY, font=font(24, True), anchor="lm")
    d.text((145, y + 70), sub, fill="#2e7d32" if ok else "#b3261e", font=font(19), anchor="lm")
    d.rounded_rectangle([1060, y + 28, 1220, y + 72], radius=8, outline=TEAL, width=2)
    d.text((1140, y + 50), "Place hold", fill=TEAL, font=font(19, True), anchor="mm")
im.save(os.path.join(OUT, "screenshot-catalog-search.png"))

# 9. Screenshot: e-book loans
im, d = window("My digital loans", "read.riverside-library.example/loans")
loans = [("Small Space Gardening", "E-book", "Due in 12 days"), ("The Quiet River", "Audiobook", "Due in 3 days"),
         ("Cooking on a Budget", "E-book", "Due in 20 days")]
d.text((40, 160), "3 of 10 loans used  ·  2 of 5 holds used", fill=INK, font=font(22), anchor="lm")
for i, (t, kind, due) in enumerate(loans):
    x = 40 + i * 410
    d.rounded_rectangle([x, 210, x + 380, 740], radius=14, outline="#d5dbe1", width=2)
    d.rectangle([x + 90, 240, x + 290, 520], fill=[TEAL, NAVY, GOLD][i])
    d.text((x + 190, 560), t, fill=INK, font=font(23, True), anchor="mm")
    d.text((x + 190, 595), f"{kind} · {due}", fill="#555", font=font(19), anchor="mm")
    d.rounded_rectangle([x + 40, 640, x + 180, 690], radius=8, fill=TEAL)
    d.text((x + 110, 665), "Read", fill="white", font=font(20, True), anchor="mm")
    d.rounded_rectangle([x + 200, 640, x + 340, 690], radius=8, outline=TEAL, width=2)
    d.text((x + 270, 665), "Return", fill=TEAL, font=font(20, True), anchor="mm")
im.save(os.path.join(OUT, "screenshot-ebook-loans.png"))

# 10. Screenshot: meeting room booking
im, d = window("Book a meeting room", "riverside-library.example/rooms/book")
d.text((40, 160), "Room: Community Room A (Main Branch, seats 40)", fill=INK, font=font(22, True), anchor="lm")
days = ["Mon 12", "Tue 13", "Wed 14", "Thu 15", "Fri 16"]
times = ["9:00", "11:00", "13:00", "15:00", "17:00"]
for j, day in enumerate(days):
    d.text((260 + j * 190, 215), day, fill=INK, font=font(20, True), anchor="mm")
for i, t in enumerate(times):
    y = 245 + i * 90
    d.text((120, y + 40), t, fill=INK, font=font(20), anchor="mm")
    for j in range(5):
        x = 170 + j * 190
        booked = (i + j) % 3 == 0
        d.rounded_rectangle([x, y, x + 175, y + 75], radius=8, fill="#f3d6d3" if booked else "#d6efe0")
        d.text((x + 87, y + 37), "Booked" if booked else "Available", fill="#8c1d18" if booked else "#1e6b3a", font=font(19), anchor="mm")
d.text((40, 735), "Bookings open 60 days ahead. Cancel at least 48 hours before to keep your deposit.", fill=INK, font=font(19), anchor="lm")
im.save(os.path.join(OUT, "screenshot-room-booking.png"))

print("drew", len([f for f in os.listdir(OUT) if f.endswith(".png")]), "images")
