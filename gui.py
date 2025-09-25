import os
import cv2
import tkinter as tk
from tkinter import filedialog, Button, Label, messagebox
from cartoonify import cartoonify_image, show_results


def save_image(cartoon, image_path):
    """Save cartoonified image in same directory with new name."""
    new_name = "cartoonified_Image"
    path1 = os.path.dirname(image_path)
    extension = os.path.splitext(image_path)[1]
    save_path = os.path.join(path1, new_name + extension)

    cv2.imwrite(save_path, cv2.cvtColor(cartoon, cv2.COLOR_RGB2BGR))
    messagebox.showinfo("Saved", f"Cartoonified image saved at:\n{save_path}")


def upload_and_cartoonify():
    """Upload image, process it, display results, and enable save button."""
    file_path = filedialog.askopenfilename(
        filetypes=[("Image Files", "*.jpg *.jpeg *.png *.bmp")]
    )
    if file_path:
        cartoon, images = cartoonify_image(file_path)
        show_results(images)

        # Add Save Button dynamically
        save_btn = Button(
            top, text="Save Cartoon Image",
            command=lambda: save_image(cartoon, file_path),
            padx=20, pady=5, bg="#364156", fg="white",
            font=("calibri", 10, "bold")
        )
        save_btn.pack(pady=20)


# Tkinter main window
top = tk.Tk()
top.geometry("500x500")
top.title("Cartoonify Your Image")
top.configure(bg="white")

label = Label(top, text="Cartoonify Your Image!", bg="white",
              font=("calibri", 20, "bold"))
label.pack(pady=30)

upload_btn = Button(
    top, text="Upload an Image",
    command=upload_and_cartoonify,
    padx=20, pady=5, bg="#364156", fg="white",
    font=("calibri", 10, "bold")
)
upload_btn.pack(pady=20)

top.mainloop()
