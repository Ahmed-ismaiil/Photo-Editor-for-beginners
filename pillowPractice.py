from PIL import Image, ImageEnhance, ImageFilter

# OPENING IMAGE
img = Image.open("placebo.jpeg")

# Resize
resized = img.resize((350, 350))
resized.save("resized.jpg")

# Convert to Black & White
bw = img.convert("L")
bw.save("BW.jpg")

# Blur
blurred = img.filter(ImageFilter.BLUR)
blurred.save("Blurred.jpg")

# Rotate
rotated = img.rotate(90)
rotated.save("Rotated.jpg")

print("Edits Done ✅")
