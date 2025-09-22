import tkinter as tk
from tkinter import filedialog, messagebox

root = tk.Tk()
root.title("Menú con atajos")

text = tk.Text(root, width=60, height=15)
text.pack(fill="both", expand=True)

def nuevo():
    text.delete("1.0", "end")

def abrir():
    ruta = filedialog.askopenfilename(filetypes=[("Texto", "*.txt"), ("Todos", "*.*")])
    if not ruta: return
    with open(ruta, "r", encoding="utf-8", errors="ignore") as f:
        text.delete("1.0", "end")
        text.insert("1.0", f.read())

def guardar():
    ruta = filedialog.asksaveasfilename(defaultextension=".txt", filetypes=[("Texto", "*.txt")])
    if not ruta: return
    with open(ruta, "w", encoding="utf-8") as f:
        f.write(text.get("1.0", "end-1c"))
    messagebox.showinfo("Guardar", "Archivo guardado.")

menubar = tk.Menu(root); root.config(menu=menubar)
filemenu = tk.Menu(menubar, tearoff=0)
menubar.add_cascade(label="Archivo", menu=filemenu)

filemenu.add_command(label="Nuevo",   accelerator="Ctrl+N", command=nuevo)
filemenu.add_command(label="Abrir…",  accelerator="Ctrl+O", command=abrir)
filemenu.add_command(label="Guardar", accelerator="Ctrl+S", command=guardar)
filemenu.add_separator()
filemenu.add_command(label="Salir",   accelerator="Ctrl+Q", command=root.quit)

# Enlaza los atajos (Windows/Linux: Control; macOS: Command es 'Meta')
root.bind_all("<Control-n>", lambda e: nuevo())
root.bind_all("<Control-o>", lambda e: abrir())
root.bind_all("<Control-s>", lambda e: guardar())
root.bind_all("<Control-q>", lambda e: root.quit())

root.mainloop()
