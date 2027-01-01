from PIL import Image, ImageDraw, ImageFont

W, H = 1080, 1080
img = Image.new("RGB", (W, H), (10, 24, 40))
d = ImageDraw.Draw(img)
d.rectangle([(0, 0), (W, 12)], fill=(34, 211, 238))

title = ImageFont.load_default(size=52)
big = ImageFont.load_default(size=110)
sub = ImageFont.load_default(size=34)
small = ImageFont.load_default(size=26)

d.text((60, 60), "Marine / Cruise", font=title, fill=(34, 211, 238))
d.text((60, 220), "2.42 m", font=big, fill=(255, 255, 255))
d.text((60, 360), "peak wave height", font=sub, fill=(200, 200, 200))
d.text((60, 470), "Monaco coast 43.74 N, 7.42 E", font=sub, fill=(200, 200, 200))
d.text((60, 510), "swell peak 1.82 m on 2027-01-02", font=sub, fill=(200, 200, 200))
d.text((60, 620), "3 of the last 14 days crossed 1.5 m", font=sub, fill=(34, 211, 238))
d.text((60, 660), "lowest day 0.36 m on 2027-01-06", font=sub, fill=(200, 200, 200))
d.text((60, 980), "Source: Open-Meteo marine API, pulled 2027-01-02", font=small, fill=(120, 120, 120))

img.save("monaco.png")
print("saved monaco.png")
