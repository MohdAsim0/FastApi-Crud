# from PIL import Image, ImageDraw, ImageFont


# # Image.open(filename)


# # creating image
# # img = Image.new('RGB', (300, 300), (255, 255, 255))
# # img.show()


# # Create Image from text
# img = Image.new('RGBA', (800, 800), 'white')
# text = """OBJECT - Booking
# Fields->
# Action-   String     d
# UserId-   Integer(optional)    d
# PropertyId-  Integer    d
# """

# font = ImageFont.truetype("arial.ttf", 75)
# # w,h = font.getsize(text)
# draw = ImageDraw.Draw(img)
# draw.text((30, 30), text, font=font, fill=(255, 255, 255, 0), spacing=20)


# img.show()

from PIL import Image, ImageDraw, ImageFont
import textwrap

# Create Image
img = Image.new('RGBA', (800, 800), 'white')

text = """OBJECT - Booking
Fields->
Action-   String     d
UserId-   Integer(optional)    d
PropertyId-  Integer    d
"""

font = ImageFont.truetype("arial.ttf", 40)  # adjust font size
draw = ImageDraw.Draw(img)

# Wrap text to fit within image width
lines = []
for line in text.split("\n"):
    wrapped = textwrap.wrap(line, width=30)  # adjust wrap width as needed
    lines.extend(wrapped if wrapped else [" "])

print(lines)

# Draw wrapped text
y = 30
for line in lines:
    bbox = draw.textbbox((0, 0), line, font=font)  # get text bounding box0
    print(bbox)  # (0, 8, 337, 45) (left, top, right, bottom)
    print(bbox[2])
    w, h = bbox[2] - bbox[0], bbox[3] - bbox[1]
    draw.text((30, y), line, font=font, fill=(0, 0, 0))  # left aligned at x=30
    y += h + 10  # add line spacing

img.show()
