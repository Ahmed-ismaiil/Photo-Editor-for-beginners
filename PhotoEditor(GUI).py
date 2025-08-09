import tkinter as tk
from tkinter import filedialog
from PIL import Image, ImageTk, ImageFilter

img = None
tk_img = None

# Open image
def open_image():
    global img, tk_img
    file_path = filedialog.askopenfilename(
        filetypes=[("Image Files", "*.jpg;*.jpeg;*.png")]
    )
    if not file_path:
        return
    img = Image.open(file_path)
    tk_img = ImageTk.PhotoImage(img)
    label.config(image=tk_img)

# Resize image
def resize_image():
    global img, tk_img
    if img is None:
        return
    img = img.resize((350, 350))
    tk_img = ImageTk.PhotoImage(img)
    label.config(image=tk_img)

# Blur image
def blur_image():
    global img, tk_img
    if img is None:
        return
    img = img.filter(ImageFilter.BLUR)
    tk_img = ImageTk.PhotoImage(img)
    label.config(image=tk_img)

# Black & white image
def bw_image():
    global img, tk_img
    if img is None:
        return
    img = img.convert("L")
    tk_img = ImageTk.PhotoImage(img)
    label.config(image=tk_img)

# Rotate image
def rotate_image():
    global img, tk_img
    if img is None:
        return
    img = img.rotate(90)
    tk_img = ImageTk.PhotoImage(img)
    label.config(image=tk_img)

# Save image
def save_image():
    global img
    if img is None:
        return
    file_path = filedialog.asksaveasfilename(defaultextension=".jpg")
    if file_path:
        img.save(file_path)

# Main window
root = tk.Tk()
root.title("Photo Editor")

label = tk.Label(root)
label.pack()

tk.Button(root, text="Open", command=open_image).pack(side=tk.LEFT, padx=5, pady=5)
tk.Button(root, text="Resize", command=resize_image).pack(side=tk.LEFT, padx=5, pady=5)
tk.Button(root, text="B/W", command=bw_image).pack(side=tk.LEFT, padx=5, pady=5)
tk.Button(root, text="Blur", command=blur_image).pack(side=tk.LEFT, padx=5, pady=5)
tk.Button(root, text="Rotate", command=rotate_image).pack(side=tk.LEFT, padx=5, pady=5)
tk.Button(root, text="Save", command=save_image).pack(side=tk.LEFT, padx=5, pady=5)

root.mainloop()
