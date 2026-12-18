"""Generate assets/print.png and assets/demo.gif with PIL (offline)."""
import os
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.join(os.path.dirname(__file__), "..")
ACCENT = (167, 139, 250)
BG = (18, 11, 38)
CARD = (38, 26, 74)
TEXT = (243, 239, 255)
MUTED = (196, 181, 253)
PLATE_COLORS = {25: (248, 113, 113), 20: (96, 165, 250), 15: (250, 204, 21),
                10: (74, 222, 128), 5: (248, 250, 252), 2.5: (253, 164, 175),
                2: (147, 197, 253), 1.5: (253, 230, 138)}


def font(size, bold=False):
    names = ["/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold
             else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"]
    for n in names:
        if os.path.exists(n):
            return ImageFont.truetype(n, size)
    return ImageFont.load_default()


def plates_for(weight, bar=20):
    rest, out = (weight - bar) / 2, []
    for p in (25, 20, 15, 10, 5, 2.5, 2, 1.5, 1.25, 1, 0.5):
        while rest >= p - 1e-9:
            out.append(p); rest = round(rest - p, 2)
    return out


def draw_barbell(d, cx, cy, weight):
    ps = plates_for(weight)
    widths = [34 if p >= 10 else 24 if p >= 2.5 else 17 for p in ps]
    total = sum(widths) + 3 * len(ps)
    d.rounded_rectangle([cx - total - 90, cy - 5, cx + total + 90, cy + 5], 5,
                        fill=(220, 212, 255))
    for sign in (-1, 1):
        x = cx + sign * 90
        for p, w in zip(ps, widths):
            h = 62 + p * 4.6
            x0 = x if sign > 0 else x - w
            d.rounded_rectangle([x0, cy - h / 2, x0 + w, cy + h / 2], 8,
                                fill=PLATE_COLORS.get(p, (226, 232, 240)),
                                outline=(255, 255, 255), width=2)
            d.text((x0 + w / 2, cy), str(p).replace(".0", ""), font=font(15, True),
                   fill=(23, 16, 46), anchor="mm")
            x += sign * (w + 3)


def frame(weight=119, w=1280, h=800):
    img = Image.new("RGB", (w, h), BG)
    d = ImageDraw.Draw(img)
    d.ellipse([w - 520, -260, w + 180, 300], fill=(59, 42, 110))
    d.text((48, 40), "ARA 1714", font=font(30, True), fill=ACCENT)
    d.text((48, 82), "Olympic Lifting Notebook", font=font(46, True), fill=TEXT)
    d.text((48, 140), "Snatch + clean & jerk · technique and load, chalk included",
           font=font(22), fill=MUTED)
    for label, x in (("EN", w - 250), ("PT", w - 178), ("ES", w - 106)):
        on = label == "EN"
        d.rounded_rectangle([x, 48, x + 60, 88], 20,
                            fill=ACCENT if on else CARD, outline=ACCENT, width=2)
        d.text((x + 30, 68), label, font=font(19, True),
               fill=(28, 16, 56) if on else MUTED, anchor="mm")
    # platform with planks and chalk dust
    d.rounded_rectangle([48, 196, 800, 560], 22, fill=(65, 48, 92), outline=(109, 84, 184), width=3)
    for x in range(108, 800, 60):
        d.line([x, 200, x, 556], fill=(52, 38, 78), width=3)
    for i, (x, y, r) in enumerate([(150, 500, 4), (300, 530, 3), (520, 505, 5),
                                   (680, 535, 3), (420, 545, 4), (720, 470, 3)]):
        d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 255, 255))
    d.text((72, 218), "CHALK UP · PLATFORM 4", font=font(19, True), fill=(235, 230, 255))
    draw_barbell(d, 424, 372, weight)
    d.text((72, 486), f"{weight} kg", font=font(58, True), fill=TEXT)
    ps = " + ".join(str(p).replace(".0", "") for p in plates_for(weight))
    d.text((320, 516), f"{ps} per side", font=font(21), fill=MUTED)
    # stat cards
    stats = [("215 kg", "TOTAL"), ("96 kg", "SNATCH BEST"), ("119 kg", "CLEAN & JERK"),
             ("96.2%", "MAKE RATE"), ("5,190 kg", "VOLUME"), ("turnover", "WEAKEST PHASE")]
    for i, (v, k) in enumerate(stats):
        x, y = 832, 196 + i * 62
        d.rounded_rectangle([x, y, w - 48, y + 52], 14, fill=CARD,
                            outline=(90, 70, 150), width=2)
        d.text((x + 18, y + 26), v, font=font(25, True), fill=TEXT, anchor="lm")
        d.text((w - 66, y + 26), k, font=font(14, True), fill=MUTED, anchor="rm")
    # warm-up ramp
    d.text((48, 592), "WARM-UP RAMP", font=font(17, True), fill=MUTED)
    ramp = [20, 48, 65, 83, 95, 105, 112, 119]
    x = 48
    for s in ramp:
        label = f"{s} kg"
        d.rounded_rectangle([x, 622, x + 118, 666], 22, fill=CARD, outline=ACCENT, width=2)
        d.text((x + 59, 644), label, font=font(19, True), fill=TEXT, anchor="mm")
        x += 132
    d.text((48, 712), "127.0.0.1:17140 · local & private · EN / PT / ES",
           font=font(20), fill=MUTED)
    return img


def main():
    os.makedirs(os.path.join(ROOT, "assets"), exist_ok=True)
    frame(119).save(os.path.join(ROOT, "assets/print.png"))
    frames = [frame(w) for w in (60, 80, 96, 108, 119, 119)]
    frames[0].save(os.path.join(ROOT, "assets/demo.gif"), save_all=True,
                   append_images=frames[1:], duration=650, loop=0)
    print("wrote assets/print.png assets/demo.gif")


if __name__ == "__main__":
    main()
