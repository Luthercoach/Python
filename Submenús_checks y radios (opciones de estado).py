import tkinter as tk

root = tk.Tk()
root.title("Submenús / Check / Radio")

menubar = tk.Menu(root); root.config(menu=menubar)

vermenu = tk.Menu(menubar, tearoff=0)
opcmenu = tk.Menu(menubar, tearoff=0)

menubar.add_cascade(label="Ver", menu=vermenu)
menubar.add_cascade(label="Opciones", menu=opcmenu)

# Variables de estado
mostrar_barra = tk.BooleanVar(value=True)
tema = tk.StringVar(value="claro")

# Checkbuttons
vermenu.add_checkbutton(label="Mostrar barra de estado", variable=mostrar_barra)

# Radiobuttons
tema_sub = tk.Menu(opcmenu, tearoff=0)
opcmenu.add_cascade(label="Tema", menu=tema_sub)
tema_sub.add_radiobutton(label="Claro",  variable=tema, value="claro")
tema_sub.add_radiobutton(label="Oscuro", variable=tema, value="oscuro")

# Item deshabilitado de ejemplo
opcmenu.add_separator()
opcmenu.add_command(label="Pro…", state="disabled")

root.mainloop()
