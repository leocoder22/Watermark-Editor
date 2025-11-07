from tkinter import *
from tkinter import filedialog
from PIL import Image, ImageTk, ImageDraw, ImageFont

root = Tk()
root.title("Watermark Editor")
root.config(pady=20, padx=20)

heading = Label(text="Watermark Generator", font=("Arial", 20, "bold"))
heading.grid(column=0, row=0, columnspan=3)

label2 = Label(root)
label2.grid(column=0, row=1, columnspan=3, pady=10)

edited_img = None
img = None


def upload_image():
    global img, edited_img

    file_path = filedialog.askopenfilename(
        title="Select an Image",
        filetypes=[("Image files", "*.jpg *.jpeg *.png *.gif *.bmp")]
    )

    if file_path:
        img = Image.open(file_path)
        img.thumbnail((500, 500))
        edited_img = img.copy()

        img_tk = ImageTk.PhotoImage(img)
        label2.config(image=img_tk)
        label2.image = img_tk

        entry_label = Label(root, text="Enter Text:")
        entry_label.grid(column=0, row=2, pady=5)
        entry = Entry(root, width=30)
        entry.grid(column=1, row=2, pady=5)

        def edit_img():
            global edited_img
            edited_img = img.copy()
            text = entry.get()
            draw = ImageDraw.Draw(edited_img)
            font = ImageFont.truetype("arial.ttf", 20)

            def update_text():
                edited_img2 = img.copy()
                location = (xdial.get(), ydial.get())
                draw2 = ImageDraw.Draw(edited_img2)
                draw2.text(location, text, fill="white", font=font)

                img_tk2 = ImageTk.PhotoImage(edited_img2)
                label2.config(image=img_tk2)
                label2.image = img_tk2

            xlocation_label = Label(text="     [X]", font=("Arial", 10))
            xlocation_label.grid(column=3, row=0)

            ylocation_label = Label(text="     [Y]", font=("Arial", 10))
            ylocation_label.grid(column=4, row=0)

            xdial = Scale(from_=0, to=500, orient="vertical", length=300, width=10)
            xdial.grid(column=3, row=1)

            ydial = Scale(from_=0, to=500, orient="vertical", length=300, width=10)
            ydial.grid(column=4, row=1)

            draw.text((0, 0), text, fill="white", font=font)

            update_text_button = Button(text="Update txt", command=update_text)
            update_text_button.grid(column=3, row=2, columnspan=2)

            img_tk2 = ImageTk.PhotoImage(edited_img)
            label2.config(image=img_tk2)
            label2.image = img_tk2

        def save_img():
            if edited_img:
                save_path = filedialog.asksaveasfilename(
                    defaultextension=".jpg",
                    filetypes=[("JPEG files", "*.jpg"), ("PNG files", "*.png")]
                )
                if save_path:
                    edited_img.save(save_path)
                    print("Image saved to:", save_path)
            else:
                print("No image to save.")

        edit_button = Button(root, text="Add Text", command=edit_img)
        edit_button.grid(column=2, row=2, padx=5)

        save_button = Button(root, text="Save Image", command=save_img)
        save_button.grid(column=1, row=3, pady=10)


upload_button = Button(root, text="Upload Image", command=upload_image)
upload_button.grid(column=1, row=4, pady=10)

root.mainloop()
