import tkinter as tk
from tkinter import filedialog, messagebox

class ImageUpscaler:
    def __init__(self, master):
        self.master = master
        self.master.title("AI-Powered Image Upscaler")
        self.create_widgets()

    def create_widgets(self):
        # Create UI Elements
        self.label = tk.Label(self.master, text="Odaberite sliku za upscale:")
        self.label.pack()

        self.select_button = tk.Button(self.master, text="Odaberi sliku", command=self.select_image)
        self.select_button.pack()

        self.scale_label = tk.Label(self.master, text="Odaberite faktor skaliranja:")
        self.scale_label.pack()

        self.scale_var = tk.IntVar(value=2)
        self.scale_options = [2, 4, 8]
        for scale in self.scale_options:
            tk.Radiobutton(self.master, text=f"{scale}x", variable=self.scale_var, value=scale).pack()

        self.mode_label = tk.Label(self.master, text="Odaberite način:")
        self.mode_label.pack()

        self.mode_var = tk.StringVar(value="AI")
        tk.Radiobutton(self.master, text="AI Upscaling", variable=self.mode_var, value="AI").pack()
        tk.Radiobutton(self.master, text="Klasično Upscaling", variable=self.mode_var, value="Classic").pack()

        self.upscale_button = tk.Button(self.master, text="Upscale", command=self.upscale_image)
        self.upscale_button.pack()

    def select_image(self):
        self.file_path = filedialog.askopenfilename()

    def upscale_image(self):
        # Implement the upscaling logic here
        messagebox.showinfo("Informacija", "Slika je uspješno uvećana!")

if __name__ == '__main__':
    root = tk.Tk()
    app = ImageUpscaler(root)
    root.mainloop()