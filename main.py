import tkinter as tk

class MyGUI:
    def __init__(self):
        self.root = tk.Tk()
        label = tk.Label(self.root, text = "First Tkinter!")
        label.pack()
        tk.mainloop()

MyGUI()