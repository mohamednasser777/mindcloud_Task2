from PIL import Image,ImageDraw
image=Image.open("a339ec9bc04d50e76ee3ef95d9f8acf5.jpg").convert("RGB")
w,h=image.size
draw = ImageDraw.Draw(image)

draw.rectangle([0, 0, w // 4, h], fill=(0, 0, 0))
image.save("newimage.jpg")
