from PIL import Image, ImageDraw, ImageFont

W, H = 1080, 1080
img = Image.new("RGB", (W, H), (11, 18, 32))
d = ImageDraw.Draw(img)
d.rectangle([(0, 0), (W, 12)], fill=(245, 158, 11))

title = ImageFont.load_default(size=52)
big = ImageFont.load_default(size=120)
sub = ImageFont.load_default(size=34)
small = ImageFont.load_default(size=26)

d.text((60, 60), "Renewable Energy", font=title, fill=(245, 158, 11))
d.text((60, 220), "14.27", font=big, fill=(255, 255, 255))
d.text((60, 360), "MJ per m2 per day", font=sub, fill=(200, 200, 200))
d.text((60, 470), "Peak daily shortwave radiation, Kuwait site", font=sub, fill=(200, 200, 200))
d.text((60, 510), "29.34 N, 47.94 E, 2027-01-01", font=sub, fill=(200, 200, 200))
d.text((60, 620), "6 of the last 14 days stayed below 10 MJ/m2", font=sub, fill=(245, 158, 11))
d.text((60, 660), "Lowest day: 2.10 MJ/m2 on 2027-01-04", font=sub, fill=(200, 200, 200))
d.text((60, 980), "Source: Open-Meteo forecast API, pulled 2027-01-02", font=small, fill=(120, 120, 120))

img.save("kuwait.png")
print("saved kuwait.png")
