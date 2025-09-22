import tkinter as tk

root = tk.Tk()
root.title("Menú contextual")
label = tk.Label(root, text="Haz clic derecho aquí", width=40, height=10)
label.pack(fill="both", expand=True)

popup = tk.Menu(root, tearoff=0)
popup.add_command(label="Cortar")
popup.add_command(label="Copiar")
popup.add_command(label="Pegar")

def mostrar_contexto(event):
    try:
        popup.tk_popup(event.x_root, event.y_root)
    finally:
        popup.grab_release()

# Windows/Linux: <Button-3>, en macOS a veces <Button-2> o Control-Click
label.bind("<Button-3>", mostrar_contexto)

root.mainloop()
