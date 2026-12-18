"""World's worst alarm clock vs an impossibly sleepy orange cat.
Caption-free scene drawn with Pillow: the clock has tried everything —
megaphone, frying pan, shaking bells — and the cat snoozes it with a paw."""

from PIL import Image, ImageDraw
import math, os

S = 2  # supersample, downscale to 1024

class D:
    """Draw in 1024-space on a 2048 canvas."""
    def __init__(self, img):
        self.d = ImageDraw.Draw(img, "RGBA")
    def _b(self, box):
        return [v * S for v in box]
    def _p(self, pts):
        return [(x * S, y * S) for x, y in pts]
    def ellipse(self, box, **kw):
        self.d.ellipse(self._b(box), **kw)
    def circle(self, cx, cy, r, **kw):
        self.ellipse([cx - r, cy - r, cx + r, cy + r], **kw)
    def rect(self, box, **kw):
        self.d.rectangle(self._b(box), **kw)
    def rrect(self, box, rad, **kw):
        self.d.rounded_rectangle(self._b(box), radius=rad * S, **kw)
    def poly(self, pts, **kw):
        self.d.polygon(self._p(pts), **kw)
    def line(self, pts, fill, width=6, joint="curve"):
        self.d.line(self._p(pts), fill=fill, width=int(width * S), joint=joint)
    def arc(self, box, a0, a1, fill, width=6):
        self.d.arc(self._b(box), a0, a1, fill=fill, width=int(width * S))
    def pieslice(self, box, a0, a1, **kw):
        self.d.pieslice(self._b(box), a0, a1, **kw)
    def curve(self, pts, fill, width=6):
        """Smooth curve through points (Catmull-Rom)."""
        p = [pts[0]] + list(pts) + [pts[-1]]
        out = []
        for i in range(len(p) - 3):
            for t in [j / 24 for j in range(24)]:
                x = 0.5 * ((2 * p[i+1][0]) + (-p[i][0] + p[i+2][0]) * t
                           + (2*p[i][0] - 5*p[i+1][0] + 4*p[i+2][0] - p[i+3][0]) * t*t
                           + (-p[i][0] + 3*p[i+1][0] - 3*p[i+2][0] + p[i+3][0]) * t*t*t)
                y = 0.5 * ((2 * p[i+1][1]) + (-p[i][1] + p[i+2][1]) * t
                           + (2*p[i][1] - 5*p[i+1][1] + 4*p[i+2][1] - p[i+3][1]) * t*t
                           + (-p[i][1] + 3*p[i+1][1] - 3*p[i+2][1] + p[i+3][1]) * t*t*t)
                out.append((x, y))
        out.append(pts[-1])
        self.line(out, fill, width)

def heart_pts(cx, cy, size, rot_deg=0, squash=1.0):
    pts = []
    r = math.radians(rot_deg)
    for i in range(80):
        t = 2 * math.pi * i / 80
        x = 16 * math.sin(t) ** 3
        y = 13 * math.cos(t) - 5 * math.cos(2*t) - 2 * math.cos(3*t) - math.cos(4*t)
        x, y = x * size / 16, -y * size / 16 * squash
        pts.append((cx + x * math.cos(r) - y * math.sin(r),
                    cy + x * math.sin(r) + y * math.cos(r)))
    return pts

def save(img):
    # downscale the 2x canvas to the required 1024x1024 PNG
    os.makedirs("/output", exist_ok=True)
    img.resize((1024, 1024), Image.LANCZOS).convert("RGB").save(
        "/output/entry.png", optimize=True)

INK = (74, 48, 40)
img = Image.new("RGB", (2048, 2048), (252, 226, 196))
d = D(img)

# wall + floor
for i in range(28):
    d.rect([0, i * 26, 1024, i * 26 + 27],
           fill=(252 - i, 226 - i, 196 - i))
d.rect([0, 800, 1024, 1024], fill=(196, 138, 102))
for x in range(-200, 1100, 150):
    d.line([(x, 1024), (x + 260, 800)], (178, 120, 88), 5)
d.ellipse([90, 880, 960, 1010], fill=(240, 170, 140))
d.ellipse([150, 905, 900, 990], fill=(246, 190, 158))

# window with a smug morning sun, top left
d.rrect([56, 56, 330, 360], 26, fill=(255, 248, 230), outline=INK, width=7 * S)
d.rect([72, 72, 314, 344], fill=(168, 216, 240))
d.circle(150, 150, 46, fill=(255, 205, 66), outline=(230, 160, 40), width=5 * S)
for a in range(0, 360, 45):
    r = math.radians(a)
    d.line([(150 + 58 * math.cos(r), 150 + 58 * math.sin(r)),
            (150 + 78 * math.cos(r), 150 + 78 * math.sin(r))], (240, 175, 50), 8)
d.ellipse([196, 250, 330, 300], fill=(255, 255, 255))
d.ellipse([80, 292, 220, 338], fill=(255, 255, 255))
d.line([(193, 72), (193, 344)], INK, 6)
d.line([(72, 208), (314, 208)], INK, 6)
d.poly([(56, 56), (120, 56), (96, 360), (56, 360)], fill=(232, 110, 96))
d.poly([(330, 56), (266, 56), (290, 360), (330, 360)], fill=(232, 110, 96))

# bed: headboard, mattress, blanket, pillow
d.rrect([330, 330, 1010, 700], 40, fill=(150, 96, 70), outline=INK, width=7 * S)
for x in (430, 570, 710, 850):
    d.line([(x, 360), (x, 690)], (128, 78, 56), 8)
d.rrect([250, 640, 1020, 880], 44, fill=(255, 246, 232), outline=INK, width=7 * S)
d.rrect([250, 730, 1020, 900], 44, fill=(84, 168, 168), outline=INK, width=7 * S)
for x in range(300, 1000, 110):
    d.curve([(x, 760), (x + 40, 800), (x, 850)], (66, 146, 146), 7)
d.rrect([560, 540, 940, 700], 70, fill=(255, 252, 244), outline=INK, width=7 * S)

# --- the cat: enormous, orange, utterly asleep, sprawled on its back ---
CAT = (245, 146, 54); CATD = (214, 110, 34); CREAM = (255, 226, 188)
# tail curling off the bed, tip twitching
d.curve([(880, 760), (990, 800), (985, 910), (905, 945)], CAT, 52)
for (x, y) in [(968, 838), (958, 890)]:
    d.line([(x - 24, y - 8), (x + 20, y + 14)], CATD, 12)
# body
d.ellipse([470, 560, 960, 850], fill=CAT, outline=INK, width=8 * S)
d.ellipse([590, 620, 860, 830], fill=CREAM)
for (x, y, a) in [(540, 600, 30), (640, 575, 15), (760, 575, -12), (870, 610, -30)]:
    d.line([(x, y), (x + 34 * math.sin(math.radians(a)), y + 52)], CATD, 14)
# hind paws kicked up in the air
for (cx, cy, tilt) in [(520, 830, -18), (905, 820, 20)]:
    d.ellipse([cx - 62, cy - 42, cx + 62, cy + 42], fill=CAT, outline=INK, width=7 * S)
    for dx in (-32, 0, 32):
        d.circle(cx + dx, cy - 14, 15, fill=(248, 170, 170), outline=INK, width=3 * S)
    d.ellipse([cx - 24, cy + 4, cx + 24, cy + 34], fill=(248, 170, 170), outline=INK, width=3 * S)
# head on the pillow, one ear flopped
d.poly([(600, 470), (565, 360), (680, 420)], fill=CAT, outline=INK, width=7 * S)
d.poly([(612, 448), (592, 392), (652, 424)], fill=(248, 170, 170))
d.poly([(800, 425), (905, 380), (880, 500)], fill=CAT, outline=INK, width=7 * S)
d.poly([(820, 442), (872, 414), (858, 480)], fill=(248, 170, 170))
d.circle(735, 545, 152, fill=CAT, outline=INK, width=8 * S)
for dx in (-56, 0, 56):
    d.line([(735 + dx, 405), (735 + dx, 452)], CATD, 13)
d.ellipse([640, 560, 830, 690], fill=CREAM)
# closed, blissful eyes; tiny open snore mouth
d.arc([618, 500, 692, 556], 15, 165, INK, 9)
d.arc([778, 500, 852, 556], 15, 165, INK, 9)
d.poly([(718, 578), (752, 578), (735, 600)], fill=(232, 110, 130), outline=INK, width=4 * S)
d.ellipse([716, 612, 754, 656], fill=(150, 70, 80), outline=INK, width=5 * S)
d.ellipse([726, 632, 744, 652], fill=(240, 140, 150))
for sgn in (-1, 1):
    for dy in (-16, 4, 24):
        d.curve([(735 + sgn * 78, 592 + dy // 2),
                 (735 + sgn * 160, 585 + dy), (735 + sgn * 215, 600 + dy)], INK, 4)
d.circle(628, 592, 26, fill=(250, 170, 140))
d.circle(842, 592, 26, fill=(250, 170, 140))
# front paw draped over toward the clock, snoozing it (drawn after clock)
# dream bubble: a fish, because of course
for (cx, cy, r) in [(905, 430, 16), (945, 385, 24), (975, 320, 34)]:
    d.circle(cx, cy, r, fill=(255, 255, 255), outline=(170, 200, 220), width=4 * S)
d.ellipse([838, 196, 1018, 300], fill=(255, 255, 255), outline=(170, 200, 220), width=5 * S)
d.poly([(960, 248), (1006, 214), (1006, 282)], fill=(110, 180, 225), outline=INK, width=4 * S)
d.ellipse([862, 218, 972, 278], fill=(110, 180, 225), outline=INK, width=4 * S)
d.circle(890, 240, 8, fill=INK)
d.arc([868, 238, 900, 264], 90, 270, INK, 4)

# --- the clock: tiny, furious, out of ideas, standing on the mattress ---
CX, CY, CR = 330, 600, 148
# spindly legs braced, leaning in
d.line([(CX - 60, CY + 128), (CX - 105, CY + 225)], INK, 16)
d.line([(CX + 60, CY + 128), (CX + 30, CY + 228)], INK, 16)
d.ellipse([CX - 150, CY + 212, CX - 62, CY + 244], fill=(70, 60, 90), outline=INK, width=5 * S)
d.ellipse([CX - 12, CY + 215, CX + 76, CY + 247], fill=(70, 60, 90), outline=INK, width=5 * S)
# bells, shaking hard (motion arcs); left bell pinned by the cat paw later
for sgn in (-1, 1):
    bx, by = CX + sgn * 118, CY - 148
    d.line([(CX + sgn * 70, CY - 105), (bx, by + 18)], INK, 13)
    d.pieslice([bx - 62, by - 52, bx + 62, by + 52], 180, 360,
               fill=(255, 196, 64), outline=INK, width=6 * S)
    d.line([(bx - 62, by), (bx + 62, by)], INK, 6)
    for rr in (84, 112):
        d.arc([bx - rr, by - rr, bx + rr, by + rr],
              200 if sgn < 0 else 250, 320 if sgn < 0 else 20, (230, 120, 60), 8)
# sprung spring + loose gear flying off its head
d.curve([(CX, CY - 150), (CX - 26, CY - 185), (CX + 26, CY - 212),
         (CX - 20, CY - 240), (CX + 8, CY - 262)], (120, 120, 140), 8)
d.circle(CX + 44, CY - 272, 17, outline=(120, 120, 140), width=8 * S)
for a in range(0, 360, 60):
    r = math.radians(a)
    d.line([(CX + 44 + 15 * math.cos(r), CY - 272 + 15 * math.sin(r)),
            (CX + 44 + 27 * math.cos(r), CY - 272 + 27 * math.sin(r))], (120, 120, 140), 8)
# body / face
d.circle(CX, CY, CR, fill=(255, 240, 214), outline=(200, 70, 60), width=20 * S)
d.circle(CX, CY, CR - 26, outline=INK, width=4 * S)
for a in range(0, 360, 30):
    r = math.radians(a)
    d.line([(CX + (CR - 48) * math.cos(r), CY + (CR - 48) * math.sin(r)),
            (CX + (CR - 34) * math.cos(r), CY + (CR - 34) * math.sin(r))], INK, 7)
# exhausted half-lidded eyes glaring at the cat, shouting mouth
for dx in (-52, 52):
    d.circle(CX + dx, CY - 44, 27, fill=(255, 255, 255), outline=INK, width=5 * S)
    d.circle(CX + dx + 12, CY - 40, 11, fill=INK)
    d.pieslice([CX + dx - 27, CY - 71, CX + dx + 27, CY - 17], 180, 360, fill=(255, 240, 214))
    d.line([(CX + dx - 27, CY - 44), (CX + dx + 27, CY - 44)], INK, 6)
    d.line([(CX + dx - 30, CY - 88), (CX + dx + 24, CY - 70)], INK, 10)
d.ellipse([CX - 30, CY + 34, CX + 34, CY + 96], fill=(150, 70, 80), outline=INK, width=6 * S)
d.ellipse([CX - 16, CY + 70, CX + 20, CY + 94], fill=(240, 140, 150))
# clock hands both pointing accusingly at the cat
d.line([(CX, CY), (CX + 96, CY - 8)], INK, 13)
d.line([(CX, CY), (CX + 66, CY + 58)], INK, 10)
d.circle(CX, CY, 13, fill=(200, 70, 60), outline=INK, width=4 * S)
# sweat drops flying
for (x, y) in [(CX - 168, CY - 90), (CX - 190, CY - 10), (CX + 175, CY - 120)]:
    d.poly([(x, y - 26), (x - 15, y + 12), (x + 15, y + 12)], fill=(110, 190, 235), outline=INK, width=3 * S)
    d.circle(x, y + 12, 15, fill=(110, 190, 235), outline=INK, width=3 * S)
# one arm: megaphone blasted straight at the cat's ear
d.curve([(CX + 128, CY + 30), (CX + 185, CY - 6), (CX + 215, CY - 52)], INK, 15)
d.poly([(CX + 196, CY - 92), (CX + 300, CY - 150), (CX + 316, CY - 44), (CX + 222, CY - 26)],
       fill=(232, 90, 80), outline=INK, width=6 * S)
d.ellipse([CX + 288, CY - 152, CX + 330, CY - 42], fill=(255, 214, 190), outline=INK, width=6 * S)
for rr in (36, 64, 92):
    d.arc([CX + 318 - rr, CY - 97 - rr, CX + 318 + rr, CY - 97 + rr], -52, 52, (232, 90, 80), 9)
# other arm: banging a frying pan with a spoon, already tried
d.curve([(CX - 128, CY + 40), (CX - 195, CY + 6), (CX - 212, CY - 62)], INK, 15)
d.circle(CX - 228, CY - 112, 56, fill=(90, 95, 115), outline=INK, width=6 * S)
d.circle(CX - 228, CY - 112, 40, fill=(130, 136, 155))
d.line([(CX - 212, CY - 62), (CX - 196, CY - 34)], INK, 13)
d.curve([(CX - 150, CY - 150), (CX - 118, CY - 196), (CX - 84, CY - 214)], (160, 110, 70), 11)
d.ellipse([CX - 102, CY - 238, CX - 58, CY - 202], fill=(200, 205, 215), outline=INK, width=4 * S)
for rr in (30, 54):
    d.arc([CX - 228 - rr, CY - 112 - rr, CX - 228 + rr, CY - 112 + rr], 130, 250, (120, 130, 160), 7)
# wreckage of earlier attempts on the floor: tipped coffee, bent trumpet
d.poly([(120, 952), (196, 952), (184, 1010), (132, 1010)], fill=(255, 255, 255), outline=INK, width=5 * S)
d.ellipse([196, 972, 300, 1002], fill=(120, 74, 44))
d.curve([(700, 968), (790, 940), (860, 962)], (220, 170, 60), 15)
d.poly([(852, 930), (916, 906), (916, 982), (852, 990)], fill=(240, 190, 70), outline=INK, width=5 * S)

# the cat's front paw lands on the clock's right bell: snooze. (the joke)
d.curve([(600, 640), (520, 560), (470, 500)], CAT, 62)
d.ellipse([402, 440, 508, 516], fill=CAT, outline=INK, width=7 * S)
for dx in (-30, 0, 30):
    d.line([(455 + dx, 452), (455 + dx, 486)], CATD, 8)
d.ellipse([428, 478, 482, 512], fill=(248, 170, 170), outline=INK, width=3 * S)

save(img)
