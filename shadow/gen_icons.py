from PIL import Image, ImageDraw, ImageFilter

INK, WALL, DARK = (23, 17, 13), (236, 201, 146), (72, 42, 26)


def render(size, inset):
    """三塊顏色、大小都不同的積木，後面拖著同一排整齊的影子。"""
    p = size * inset
    w = size - 2 * p
    img = Image.new("RGB", (size, size), INK)
    ImageDraw.Draw(img).rounded_rectangle([p, p, p + w, p + w], radius=w * 0.2, fill=WALL)

    sh = Image.new("L", (size, size), 0)
    d = ImageDraw.Draw(sh)
    for i in range(3):
        x = p + w * (0.17 + 0.23 * i)
        d.rectangle([x, p + w * 0.18, x + w * 0.20, p + w * 0.38], fill=255)
    img.paste(Image.new("RGB", (size, size), DARK), mask=sh.filter(ImageFilter.GaussianBlur(w * 0.012)))

    d = ImageDraw.Draw(img)
    for x, y, s, c in [(0.26, 0.60, 0.15, (186, 72, 48)), (0.47, 0.52, 0.19, (70, 112, 112)), (0.68, 0.68, 0.11, (214, 158, 62))]:
        x, y, s = p + w * x, p + w * y, w * s
        d.line([(x + s / 2, y), (x + s / 2, p + w * 0.9)], fill=DARK, width=max(1, round(w * 0.012)))
        d.rectangle([x, y, x + s, y + s], fill=c)
    return img


render(192, 0.10).save("icon-192.png")
render(512, 0.10).save("icon-512.png")
render(180, 0.10).save("apple-touch-icon.png")
# maskable：安全區只有中央 80%，圖案縮更多
render(512, 0.22).save("icon-maskable-512.png")
