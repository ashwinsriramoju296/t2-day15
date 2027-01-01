from PIL import Image, ImageDraw, ImageFont

W, H = 1080, 1080
img = Image.new("RGB", (W, H), (12, 18, 28))
d = ImageDraw.Draw(img)
d.rectangle([(0, 0), (W, 12)], fill=(56, 189, 248))

title = ImageFont.load_default(size=46)
big = ImageFont.load_default(size=110)
sub = ImageFont.load_default(size=34)
small = ImageFont.load_default(size=26)

d.text((60, 60), "Hardware / IoT / VLSI / Chip Design", font=title, fill=(56, 189, 248))
d.text((60, 220), "96%", font=big, fill=(255, 255, 255))
d.text((60, 360), "peak relative humidity", font=sub, fill=(200, 200, 200))
d.text((60, 470), "Bahrain site 26.03 N, 50.51 E", font=sub, fill=(200, 200, 200))
d.text((60, 510), "max temperature 23.5 C on 2026-12-31", font=sub, fill=(200, 200, 200))
d.text((60, 620), "4 of the last 12 days crossed 90% humidity", font=sub, fill=(56, 189, 248))
d.text((60, 660), "humidity range 72% to 96%", font=sub, fill=(200, 200, 200))
d.text((60, 980), "Source: Open-Meteo forecast API, pulled 2027-01-02", font=small, fill=(120, 120, 120))

img.save("bahrain.png")
print("saved bahrain.png")
