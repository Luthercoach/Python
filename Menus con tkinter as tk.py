import tkinter as tk
from tkinter import messagebox

root = tk.Tk()
root.title("Menú mínimo")

menubar = tk.Menu(root)
root.config(menu=menubar)

filemenu = tk.Menu(menubar, tearoff=0)
editmenu = tk.Menu(menubar, tearoff=0)
helpmenu = tk.Menu(menubar, tearoff=0)

menubar.add_cascade(label="Archivo", menu=filemenu)
menubar.add_cascade(label="Editar", menu=editmenu)
menubar.add_cascade(label="Ayuda", menu=helpmenu)

filemenu.add_command(label="Nuevo")
filemenu.add_command(label="Abrir…")
filemenu.add_separator()
filemenu.add_command(label="Salir", command=root.quit)

editmenu.add_command(label="Deshacer")
editmenu.add_separator()
editmenu.add_command(label="Copiar")
editmenu.add_command(label="Pegar")

helpmenu.add_command(label="Acerca de…", command=lambda: messagebox.showinfo("Acerca de", "Demo Tkinter"))

root.mainloop()
